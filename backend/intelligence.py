
from datetime import date, datetime

from backend.transactions import get_transactions


def parse_transaction_date(date_text):
    """Convert a stored transaction date into a date object."""

    supported_formats = (
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%m/%d/%Y",
    )

    for date_format in supported_formats:
        try:
            return datetime.strptime(
                str(date_text).strip(),
                date_format
            ).date()
        except ValueError:
            continue

    return None


def get_previous_month(year, month):
    """Return the year and month immediately before the given month."""

    if month == 1:
        return year - 1, 12

    return year, month - 1


def generate_spending_report(reference_date=None):
    """
    Analyze transaction history and generate a monthly
    spending intelligence report.
    """

    if reference_date is None:
        reference_date = date.today()

    current_year = reference_date.year
    current_month = reference_date.month

    previous_year, previous_month = get_previous_month(
        current_year,
        current_month
    )

    transactions = get_transactions()

    current_income = 0.0
    current_expenses = 0.0
    previous_expenses = 0.0

    category_totals = {}
    valid_transactions = 0
    invalid_dates = 0

    for transaction in transactions:
        transaction_id, title, amount, category, transaction_type, date_text = transaction

        transaction_date = parse_transaction_date(date_text)

        if transaction_date is None:
            invalid_dates += 1
            continue

        amount = float(amount)

        valid_transactions += 1

        if (
            transaction_date.year == current_year
            and transaction_date.month == current_month
        ):
            if transaction_type == "Income":
                current_income += amount

            elif transaction_type == "Expense":
                current_expenses += amount

                category_totals[category] = (
                    category_totals.get(category, 0.0) + amount
                )

        elif (
            transaction_date.year == previous_year
            and transaction_date.month == previous_month
            and transaction_type == "Expense"
        ):
            previous_expenses += amount

    savings = current_income - current_expenses

    if current_income > 0:
        savings_rate = (savings / current_income) * 100
    else:
        savings_rate = 0.0

    if previous_expenses > 0:
        spending_change = (
            (current_expenses - previous_expenses)
            / previous_expenses
        ) * 100
    else:
        spending_change = None

    if category_totals:
        highest_category = max(
            category_totals,
            key=category_totals.get
        )
        highest_category_amount = category_totals[highest_category]
    else:
        highest_category = None
        highest_category_amount = 0.0

    insights = []

    if current_income == 0 and current_expenses == 0:
        insights.append(
            "No income or expense transactions recorded this month."
        )

    if current_income > 0:
        if savings > 0:
            insights.append(
                f"You have saved Rs. {savings:,.2f} this month."
            )
        elif savings < 0:
            insights.append(
                f"Your expenses exceed your income by Rs. {abs(savings):,.2f}."
            )
        else:
            insights.append(
                "Your income and expenses are currently equal."
            )

    if highest_category:
        insights.append(
            f"Your highest spending category is {highest_category} "
            f"(Rs. {highest_category_amount:,.2f})."
        )

    if spending_change is not None:
        if spending_change > 0:
            insights.append(
                f"Your spending increased by {spending_change:.1f}% "
                "compared with last month."
            )
        elif spending_change < 0:
            insights.append(
                f"Your spending decreased by {abs(spending_change):.1f}% "
                "compared with last month."
            )
        else:
            insights.append(
                "Your spending is unchanged compared with last month."
            )

    return {
        "month": reference_date.strftime("%B %Y"),
        "total_income": round(current_income, 2),
        "total_expenses": round(current_expenses, 2),
        "savings": round(savings, 2),
        "savings_rate": round(savings_rate, 2),
        "previous_month_expenses": round(previous_expenses, 2),
        "spending_change_percent": (
            round(spending_change, 2)
            if spending_change is not None
            else None
        ),
        "category_totals": {
            category: round(total, 2)
            for category, total in category_totals.items()
        },
        "highest_spending_category": highest_category,
        "highest_category_amount": round(
            highest_category_amount, 2
        ),
        "transaction_count": valid_transactions,
        "invalid_date_count": invalid_dates,
        "insights": insights,
    }




