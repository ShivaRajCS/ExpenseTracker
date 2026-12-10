
import unittest
import sqlite3
import tempfile
import os

from unittest.mock import patch

from backend.transactions import (
    add_transaction,
    get_transactions,
    delete_transaction,
    get_filtered_transactions
)


class TestTransactions(unittest.TestCase):

    def setUp(self):

        # Create a temporary database for testing
        self.temp_directory = tempfile.TemporaryDirectory()

        self.database_path = os.path.join(
            self.temp_directory.name,
            "test_expenses.db"
        )

        # Create the test database table
        connection = sqlite3.connect(self.database_path)

        connection.execute("""
            CREATE TABLE transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                transaction_type TEXT NOT NULL,
                date TEXT NOT NULL
            )
        """)

        connection.commit()
        connection.close()

        # Redirect transaction functions to the test database
        self.database_patcher = patch(
            "backend.transactions.connect_db",
            side_effect=lambda: sqlite3.connect(self.database_path)
        )

        self.database_patcher.start()

        # Insert sample records
        add_transaction(
            "Office Lunch",
            250,
            "Food",
            "Expense",
            "2026-12-05"
        )

        add_transaction(
            "Monthly Salary",
            35000,
            "Salary",
            "Income",
            "2026-12-01"
        )

        add_transaction(
            "Bus Travel",
            100,
            "Transport",
            "Expense",
            "2026-12-03"
        )

    def tearDown(self):

        self.database_patcher.stop()
        self.temp_directory.cleanup()

    def test_add_transaction(self):

        add_transaction(
            "Electricity Bill",
            1200,
            "Bills",
            "Expense",
            "2026-12-06"
        )

        transactions = get_transactions()

        self.assertEqual(len(transactions), 4)

    def test_get_transactions(self):

        transactions = get_transactions()

        self.assertEqual(len(transactions), 3)

    def test_delete_transaction(self):

        transactions = get_transactions()

        transaction_id = transactions[0][0]

        delete_transaction(transaction_id)

        remaining = get_transactions()

        self.assertEqual(len(remaining), 2)

    def test_search_transaction(self):

        results = get_filtered_transactions(
            search_text="Lunch"
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][1], "Office Lunch")

    def test_filter_by_category(self):

        results = get_filtered_transactions(
            category="Food"
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][3], "Food")

    def test_filter_by_transaction_type(self):

        results = get_filtered_transactions(
            transaction_type="Income"
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][4], "Income")

    def test_filter_by_date(self):

        results = get_filtered_transactions(
            start_date="2026-12-02",
            end_date="2026-12-05"
        )

        self.assertEqual(len(results), 2)


    
    def test_search_no_results(self):

        results = get_filtered_transactions(
            search_text="NonExistingTransaction"
        )

        self.assertEqual(results, [])

    def test_filter_by_multiple_conditions(self):

        results = get_filtered_transactions(
            category="Food",
            transaction_type="Expense"
        )

        for transaction in results:
            self.assertEqual(transaction[3], "Food")
            self.assertEqual(transaction[4], "Expense")



if __name__ == "__main__":

    unittest.main()
