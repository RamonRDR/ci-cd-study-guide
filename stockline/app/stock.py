"""Stock rules and storage. A quantity is always the sum of its movements."""

import sqlite3
from contextlib import closing

LIMIT = 1_000_000


class InvalidMovement(ValueError):
    """The movement itself is wrong, whatever the stock is."""


class NotEnoughStock(Exception):
    """The movement is valid, but the stock cannot provide it."""


def check_movement(data):
    """Return (sku, change) or raise InvalidMovement with a message for the client."""
    if not isinstance(data, dict) or set(data) != {"sku", "change"}:
        raise InvalidMovement("send exactly sku and change")
    sku, change = data["sku"], data["change"]
    if not isinstance(sku, str) or not 1 <= len(sku) <= 40 or not sku.isascii() or not sku.isprintable():
        raise InvalidMovement("sku must be 1 to 40 printable ASCII characters")
    if type(change) is not int or change == 0 or abs(change) > LIMIT:
        raise InvalidMovement(f"change must be a nonzero integer from -{LIMIT} to {LIMIT}")
    return sku, change


class Stock:
    """Movements in a SQLite file or, when the address starts with postgresql://, in PostgreSQL."""

    def __init__(self, address):
        self.address = address
        self.postgres = address.startswith("postgresql://")
        key = "BIGINT GENERATED ALWAYS AS IDENTITY" if self.postgres else "INTEGER"
        with closing(self.connect()) as connection, connection:
            if self.postgres:
                # Two copies that start together would both try to create the table. The number is arbitrary.
                connection.execute("SELECT pg_advisory_xact_lock(8090)")
            connection.execute(
                f"CREATE TABLE IF NOT EXISTS movements (id {key} PRIMARY KEY, sku TEXT NOT NULL, change INTEGER NOT NULL)"
            )

    def connect(self):
        if self.postgres:
            # Imported only here: with SQLite, Stockline needs no library.
            import psycopg

            return psycopg.connect(self.address, connect_timeout=5)
        return sqlite3.connect(self.address, timeout=5)

    def quantities(self):
        with closing(self.connect()) as connection:
            rows = connection.execute("SELECT sku, SUM(change) FROM movements GROUP BY sku").fetchall()
        # Sorted here, because each database orders text in its own way.
        return dict(sorted(rows))

    def move(self, sku, change):
        """Record one movement and return the new quantity."""
        mark = "%s" if self.postgres else "?"
        with closing(self.connect()) as connection, connection:
            # Take the write lock before reading, so two withdrawals cannot use the same units.
            connection.execute("LOCK TABLE movements IN EXCLUSIVE MODE" if self.postgres else "BEGIN IMMEDIATE")
            row = connection.execute(f"SELECT COALESCE(SUM(change), 0) FROM movements WHERE sku = {mark}", (sku,))
            quantity = row.fetchone()[0] + change
            if quantity < 0:
                raise NotEnoughStock(f"only {quantity - change} in stock")
            connection.execute(f"INSERT INTO movements (sku, change) VALUES ({mark}, {mark})", (sku, change))
        return quantity
