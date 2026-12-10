

from backend.database import connect_db


def get_expenses_by_category():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        WHERE transaction_type = ?
        GROUP BY category
    """, ("Expense",))

    results = cursor.fetchall()

    connection.close()

    return results


def get_income_expense_totals():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT transaction_type, SUM(amount)
        FROM transactions
        GROUP BY transaction_type
    """)

    results = cursor.fetchall()

    connection.close()

    totals = {
        "Income": 0,
        "Expense": 0
    }

    for transaction_type, amount in results:
        totals[transaction_type] = amount or 0

    return totals


if __name__ == "__main__":

    print("Category expenses:", get_expenses_by_category())

    print("Financial totals:", get_income_expense_totals())
