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
        raise InvalidMovement("change must be a nonzero integer from -%d to %d" % (LIMIT, LIMIT))
    return sku, change


class Stock:
    def __init__(self, path):
        self.path = path
        with closing(self.connect()) as connection, connection:
            connection.execute("CREATE TABLE IF NOT EXISTS movements ("
                               "id INTEGER PRIMARY KEY, sku TEXT NOT NULL, change INTEGER NOT NULL)")

    def connect(self):
        return sqlite3.connect(self.path, timeout=5)

    def quantities(self):
        with closing(self.connect()) as connection:
            rows = connection.execute("SELECT sku, SUM(change) FROM movements GROUP BY sku ORDER BY sku")
            return dict(rows.fetchall())

    def move(self, sku, change):
        """Record one movement and return the new quantity."""
        with closing(self.connect()) as connection, connection:
            # Take the write lock before reading, so two withdrawals cannot use the same units.
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute("SELECT COALESCE(SUM(change), 0) FROM movements WHERE sku = ?", (sku,))
            quantity = row.fetchone()[0] + change
            if quantity < 0:
                raise NotEnoughStock("only %d in stock" % (quantity - change))
            connection.execute("INSERT INTO movements (sku, change) VALUES (?, ?)", (sku, change))
        return quantity
