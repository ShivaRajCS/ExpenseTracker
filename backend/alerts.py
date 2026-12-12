
from datetime import datetime, date
from backend.database import connect_db


def previous_month(month):
    current = datetime.strptime(month, "%Y-%m")
    if current.month == 1:
        return f"{current.year - 1}-12"
    return f"{current.year}-{current.month - 1:02d}"


def generate_smart_alerts(month=None):
    if month is None:
        month = date.today().strftime("%Y-%m")

    # Validate month format
    datetime.strptime(month, "%Y-%m")
    last_month = previous_month(month)

    connection = connect_db()
    cursor = connection.cursor()

    try:
        # Get budget usage and spending for each budget category
        cursor.execute("""
            SELECT
                b.category,
                b.monthly_limit,
                COALESCE(SUM(t.amount), 0)
            FROM budgets b
            LEFT JOIN transactions t
                ON t.category = b.category
                AND t.transaction_type = 'Expense'
                AND substr(t.date, 1, 7) = b.month
            WHERE b.month = ?
            GROUP BY b.id, b.category, b.monthly_limit
            ORDER BY b.category
        """, (month,))

        budget_rows = cursor.fetchall()

        # Get current month's category spending
        cursor.execute("""
            SELECT category, SUM(amount)
            FROM transactions
            WHERE transaction_type = 'Expense'
              AND substr(date, 1, 7) = ?
            GROUP BY category
        """, (month,))

        current_spending = {
            category: float(amount)
            for category, amount in cursor.fetchall()
        }

        # Get previous month's category spending
        cursor.execute("""
            SELECT category, SUM(amount)
            FROM transactions
            WHERE transaction_type = 'Expense'
              AND substr(date, 1, 7) = ?
            GROUP BY category
        """, (last_month,))

        previous_spending = {
            category: float(amount)
            for category, amount in cursor.fetchall()
        }

    finally:
        connection.close()

    alerts = []

    # 1. Budget warnings
    for category, limit, spent in budget_rows:
        limit = float(limit)
        spent = float(spent)
        percentage = (spent / limit) * 100 if limit else 0

        if percentage >= 100:
            alerts.append({
                "level": "Critical",
                "category": category,
                "message": (
                    f"{category}: Rs.{spent:,.2f} spent "
                    f"against Rs.{limit:,.2f} budget."
                ),
                "recommendation": (
                    "You have exceeded this month's budget. "
                    "Reduce further spending in this category."
                ),
            })

        elif percentage >= 80:
            remaining = limit - spent
            alerts.append({
                "level": "Warning",
                "category": category,
                "message": (
                    f"{category}: {percentage:.1f}% of budget used. "
                    f"Rs.{remaining:,.2f} remaining."
                ),
                "recommendation": (
                    "You are approaching your budget limit. "
                    "Monitor additional purchases."
                ),
            })

    # 2. Unusual spending increases
    for category, current_amount in current_spending.items():
        previous_amount = previous_spending.get(category, 0)

        if previous_amount > 0:
            increase = current_amount - previous_amount
            increase_percent = (increase / previous_amount) * 100

            if increase >= 1000 and increase_percent >= 50:
                alerts.append({
                    "level": "Warning",
                    "category": category,
                    "message": (
                        f"{category} spending increased by "
                        f"{increase_percent:.1f}% compared with "
                        f"{last_month}."
                    ),
                    "recommendation": (
                        f"Spending increased from Rs.{previous_amount:,.2f} "
                        f"to Rs.{current_amount:,.2f}. Review recent "
                        "transactions in this category."
                    ),
                })

    # 3. Potential savings opportunities
    sorted_categories = sorted(
        current_spending.items(),
        key=lambda item: item[1],
        reverse=True
    )

    recommendations = []

    for category, amount in sorted_categories[:3]:
        if amount > 0:
            potential_saving = amount * 0.10
            recommendations.append({
                "category": category,
                "spent": amount,
                "potential_saving": potential_saving,
                "message": (
                    f"Reducing {category} spending by 10% could save "
                    f"approximately Rs.{potential_saving:,.2f}."
                ),
            })

    # 4. Summary
    total_spending = sum(current_spending.values())
    critical_count = sum(
        1 for alert in alerts if alert["level"] == "Critical"
    )
    warning_count = sum(
        1 for alert in alerts if alert["level"] == "Warning"
    )

    return {
        "month": month,
        "total_spending": total_spending,
        "critical_count": critical_count,
        "warning_count": warning_count,
        "alerts": alerts,
        "recommendations": recommendations,
    }
