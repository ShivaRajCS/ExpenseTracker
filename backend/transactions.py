
from backend.database import connect_db


def add_transaction(title, amount, category, transaction_type, date):
    connection = connect_db()
    cursor = connection.cursor()

    query = """
        INSERT INTO transactions
        (title, amount, category, transaction_type, date)
        VALUES (?, ?, ?, ?, ?)
    """

    values = (title, amount, category, transaction_type, date)

    cursor.execute(query, values)

    connection.commit()
    connection.close()

    print("Transaction added successfully!")


def get_transactions():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM transactions")

    transactions = cursor.fetchall()

    connection.close()

    return transactions



def get_filtered_transactions(
    search_text="",
    category="All",
    transaction_type="All",
    start_date="",
    end_date=""
):

    connection = connect_db()
    cursor = connection.cursor()

    query = "SELECT * FROM transactions"
    conditions = []
    values = []

    # Search by title or category
    if search_text:
        conditions.append(
            "(title LIKE ? OR category LIKE ?)"
        )

        search_value = f"%{search_text}%"

        values.extend([
            search_value,
            search_value
        ])

    # Filter by category
    if category != "All":
        conditions.append("category = ?")
        values.append(category)

    # Filter by transaction type
    if transaction_type != "All":
        conditions.append("transaction_type = ?")
        values.append(transaction_type)

    # Filter by starting date
    if start_date:
        conditions.append("date >= ?")
        values.append(start_date)

    # Filter by ending date
    if end_date:
        conditions.append("date <= ?")
        values.append(end_date)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY date DESC, id DESC"

    cursor.execute(query, values)

    transactions = cursor.fetchall()

    connection.close()

    return transactions

    


def delete_transaction(transaction_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )

    connection.commit()

    deleted_count = cursor.rowcount

    connection.close()

    if deleted_count > 0:
        print("Transaction deleted successfully!")
    else:
        print("Transaction not found!")


if __name__ == "__main__":
    print("Transaction module is ready!")
   
    # add_transaction(
    #     "Office Lunch",
    #     250,
    #     "Food",
    #     "Expense",
    #     "2026-12-05"
    # )

    # print(get_transactions())



