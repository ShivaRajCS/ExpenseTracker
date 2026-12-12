
from backend.database import connect_db


def set_budget(category, monthly_limit, month):
    """Create or update a monthly category budget."""

    category = category.strip()

    if not category:
        raise ValueError("Category cannot be empty.")

    if monthly_limit <= 0:
        raise ValueError("Budget must be greater than zero.")

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO budgets (category, monthly_limit, month)
        VALUES (?, ?, ?)
        ON CONFLICT(category, month)
        DO UPDATE SET monthly_limit = excluded.monthly_limit
    """, (category, monthly_limit, month))

    connection.commit()
    connection.close()


def get_budgets(month):
    """Return all budgets for a selected month."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, category, monthly_limit, month
        FROM budgets
        WHERE month = ?
        ORDER BY category
    """, (month,))

    budgets = cursor.fetchall()
    connection.close()

    return budgets


def get_budget_status(month):
    """Compare each category budget against actual expenses."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            b.id,
            b.category,
            b.monthly_limit,
            COALESCE(SUM(t.amount), 0) AS spent
        FROM budgets b
        LEFT JOIN transactions t
            ON t.category = b.category
            AND t.transaction_type = 'Expense'
            AND substr(t.date, 1, 7) = b.month
        WHERE b.month = ?
        GROUP BY b.id, b.category, b.monthly_limit
        ORDER BY b.category
    """, (month,))

    rows = cursor.fetchall()
    connection.close()

    results = []

    for budget_id, category, limit, spent in rows:

        remaining = limit - spent
        percentage = (spent / limit) * 100

        if percentage >= 100:
            status = "Exceeded"
        elif percentage >= 80:
            status = "Warning"
        else:
            status = "On Track"

        results.append({
            "id": budget_id,
            "category": category,
            "budget": limit,
            "spent": spent,
            "remaining": remaining,
            "percentage": percentage,
            "status": status
        })

    return results 


def delete_budget(budget_id):
    """Delete a budget without affecting transactions."""

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM budgets WHERE id = ?",
        (budget_id,)
    )

    connection.commit()
    deleted = cursor.rowcount > 0
    connection.close()

    return deleted
