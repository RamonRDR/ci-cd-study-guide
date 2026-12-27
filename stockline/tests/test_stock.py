import tempfile
import threading
import unittest
from pathlib import Path

from app.stock import InvalidMovement, NotEnoughStock, Stock, check_movement


class CheckMovementTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check_movement({"sku": "BOLT-M8", "change": -3}), ("BOLT-M8", -3))

    def test_invalid(self):
        for data in (
            None,
            [],
            {},
            {"sku": "A"},
            {"sku": "A", "change": 1, "x": 1},
            {"sku": "", "change": 1},
            {"sku": "A" * 41, "change": 1},
            {"sku": "A\n", "change": 1},
            {"sku": 1, "change": 1},
            {"sku": "A", "change": 0},
            {"sku": "A", "change": True},
            {"sku": "A", "change": 1.0},
            {"sku": "A", "change": 1_000_001},
        ):
            with self.subTest(data=data), self.assertRaises(InvalidMovement):
                check_movement(data)


class StockTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = str(Path(folder.name) / "test.db")
        self.stock = Stock(self.path)

    def test_quantity_is_the_sum_of_movements(self):
        self.assertEqual(self.stock.move("BOLT-M8", 10), 10)
        self.assertEqual(self.stock.move("BOLT-M8", -4), 6)
        self.stock.move("NUT-M8", 5)
        self.assertEqual(self.stock.quantities(), {"BOLT-M8": 6, "NUT-M8": 5})

    def test_refused_withdrawal_changes_nothing(self):
        self.stock.move("BOLT-M8", 2)
        with self.assertRaisesRegex(NotEnoughStock, "only 2 in stock"):
            self.stock.move("BOLT-M8", -3)
        self.assertEqual(self.stock.quantities(), {"BOLT-M8": 2})

    def test_data_survives_a_new_instance(self):
        self.stock.move("BOLT-M8", 2)
        self.assertEqual(Stock(self.path).quantities(), {"BOLT-M8": 2})

    def test_simultaneous_withdrawals_never_go_below_zero(self):
        self.stock.move("BOLT-M8", 5)
        refused = []

        def withdraw():
            try:
                self.stock.move("BOLT-M8", -1)
            except NotEnoughStock:
                refused.append(1)

        threads = [threading.Thread(target=withdraw) for _ in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual((self.stock.quantities(), len(refused)), ({"BOLT-M8": 0}, 3))


if __name__ == "__main__":
    unittest.main()
