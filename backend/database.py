
import sqlite3


def connect_db():
    connection = sqlite3.connect("database/expenses.db")
    return connection


def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    # Existing transactions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    # New monthly budgets table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            monthly_limit REAL NOT NULL CHECK(monthly_limit > 0),
            month TEXT NOT NULL,
            UNIQUE(category, month)
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_table()
    print("Database tables created successfully!")



# import sqlite3


# def connect_db():
#     connection = sqlite3.connect("database/expenses.db")
#     return connection


# def create_table():
#     connection = connect_db()

#     cursor = connection.cursor()

#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS transactions (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             title TEXT NOT NULL,
#             amount REAL NOT NULL,
#             category TEXT NOT NULL,
#             transaction_type TEXT NOT NULL,
#             date TEXT NOT NULL
#         )
#     """)

#     connection.commit()
#     connection.close()


# if __name__ == "__main__":
#     create_table()
#     print("Database created successfully!")
