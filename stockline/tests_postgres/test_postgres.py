"""The same promises of Stockline, kept by PostgreSQL. STOCKLINE_TEST_DB holds the address of a test database."""

import http.client
import json
import os
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from uuid import uuid4

from app.server import make_server
from app.stock import NotEnoughStock, Stock

ADDRESS = os.environ.get("STOCKLINE_TEST_DB", "")


def setUpModule():
    # A skipped test would leave the pipeline green without testing anything.
    if not ADDRESS.startswith("postgresql://"):
        raise RuntimeError("set STOCKLINE_TEST_DB to the postgresql:// address of a test database")


class PostgresTests(unittest.TestCase):
    def setUp(self):
        # Each test works in its own schema, so it never reads or deletes the data of another one.
        self.schema = "test_" + uuid4().hex
        self.administer(f"CREATE SCHEMA {self.schema}")
        self.addCleanup(self.administer, f"DROP SCHEMA {self.schema} CASCADE")
        separator = "&" if "?" in ADDRESS else "?"
        self.address = f"{ADDRESS}{separator}options=-csearch_path%3D{self.schema}"

    def administer(self, command):
        import psycopg

        with psycopg.connect(ADDRESS, connect_timeout=5) as connection:
            connection.execute(command)

    def together(self, action, times):
        """Run the action in several threads that start at the same moment, and return the errors."""
        barrier = threading.Barrier(times)

        def run():
            barrier.wait()
            action()

        with ThreadPoolExecutor(times) as pool:
            errors = [future.exception() for future in [pool.submit(run) for _ in range(times)]]
        return [error for error in errors if error]

    def test_quantity_is_the_sum_of_movements(self):
        stock = Stock(self.address)
        self.assertEqual(stock.move("bolt", 10), 10)
        self.assertEqual(stock.move("bolt", -4), 6)
        stock.move("NUT-M8", 5)
        quantities = Stock(self.address).quantities()
        self.assertEqual(list(quantities.items()), [("NUT-M8", 5), ("bolt", 6)])

    def test_refused_withdrawal_changes_nothing(self):
        stock = Stock(self.address)
        stock.move("BOLT-M8", 2)
        with self.assertRaisesRegex(NotEnoughStock, "only 2 in stock"):
            stock.move("BOLT-M8", -3)
        self.assertEqual(stock.quantities(), {"BOLT-M8": 2})

    def test_simultaneous_withdrawals_never_go_below_zero(self):
        stock = Stock(self.address)
        stock.move("BOLT-M8", 5)
        errors = self.together(lambda: stock.move("BOLT-M8", -1), 8)
        self.assertEqual([type(error) for error in errors], [NotEnoughStock] * 3)
        self.assertEqual(stock.quantities(), {"BOLT-M8": 0})

    def test_copies_that_start_together_share_the_table(self):
        self.assertEqual(self.together(lambda: Stock(self.address), 8), [])

    def test_the_api_answers_with_postgresql(self):
        server = make_server("127.0.0.1", 0, self.address)
        server.RequestHandlerClass.log_message = lambda *args: None
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        with closing(http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=10)) as connection:
            for method, path, body, expected in (
                ("GET", "/health", None, (200, {"status": "ok"})),
                ("POST", "/movements", {"sku": "BOLT-M8", "change": 3}, (201, {"sku": "BOLT-M8", "quantity": 3})),
                ("POST", "/movements", {"sku": "BOLT-M8", "change": -4}, (409, {"error": "only 3 in stock"})),
            ):
                connection.request(method, path, body and json.dumps(body))
                response = connection.getresponse()
                self.assertEqual((response.status, json.loads(response.read())), expected)


if __name__ == "__main__":
    unittest.main()
