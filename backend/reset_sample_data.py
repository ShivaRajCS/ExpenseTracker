
import shutil
import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_DIR / "database" / "expenses.db"
BACKUP_PATH = PROJECT_DIR / "database" / "expenses_backup_before_reset.db"

# Preserve the existing database before replacing its records.
if DATABASE_PATH.exists():
    shutil.copy2(DATABASE_PATH, BACKUP_PATH)
    print(f"Backup created: {BACKUP_PATH.name}")

# Realistic sample transactions across two months.
sample_transactions = [
    # November 2026
    ("Monthly Salary", 45000, "Salary", "Income", "2026-11-01"),
    ("Freelance Project", 5000, "Other", "Income", "2026-11-10"),
    ("House Rent", 10000, "Bills", "Expense", "2026-11-02"),
    ("Groceries", 3500, "Food", "Expense", "2026-11-05"),
    ("Fuel", 2000, "Transport", "Expense", "2026-11-08"),
    ("Shopping", 2500, "Shopping", "Expense", "2026-11-15"),
    ("Electricity Bill", 1500, "Bills", "Expense", "2026-11-20"),

    # December 2026
    ("Monthly Salary", 45000, "Salary", "Income", "2026-12-01"),
    ("Freelance Project", 8000, "Other", "Income", "2026-12-05"),
    ("House Rent", 10000, "Bills", "Expense", "2026-12-02"),
    ("Groceries", 4000, "Food", "Expense", "2026-12-04"),
    ("Fuel", 2200, "Transport", "Expense", "2026-12-06"),
    ("Shopping", 3000, "Shopping", "Expense", "2026-12-08"),
    ("Restaurant Visit", 1200, "Food", "Expense", "2026-12-10"),
]

connection = sqlite3.connect(DATABASE_PATH)

try:
    cursor = connection.cursor()

    cursor.execute("DELETE FROM transactions")

    cursor.executemany(
        """
        INSERT INTO transactions
        (title, amount, category, transaction_type, date)
        VALUES (?, ?, ?, ?, ?)
        """,
        sample_transactions
    )

    connection.commit()

    print(f"Successfully inserted {len(sample_transactions)} sample transactions.")

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()
