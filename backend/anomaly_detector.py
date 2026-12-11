
from collections import defaultdict
from statistics import mean

from backend.transactions import get_transactions


def detect_spending_anomalies(threshold=2.0):
    transactions = get_transactions()

    categories = defaultdict(list)
    expenses = []

    for transaction in transactions:
        transaction_id, title, amount, category, transaction_type, date_text = transaction

        if transaction_type != "Expense":
            continue

        expense = {
            "id": transaction_id,
            "title": title,
            "amount": float(amount),
            "category": category,
            "date": date_text,
        }

        categories[category].append(expense)
        expenses.append(expense)

    anomalies = []

    for expense in expenses:
        peers = [
            item["amount"]
            for item in categories[expense["category"]]
            if item["id"] != expense["id"]
        ]

        if len(peers) < 2:
            continue

        average = mean(peers)

        if average <= 0:
            continue

        ratio = expense["amount"] / average

        if ratio >= threshold:
            anomalies.append({
                **expense,
                "category_average": round(average, 2),
                "increase_ratio": round(ratio, 2),
                "message": (
                    f"{expense['title']} is unusually high: "
                    f"Rs. {expense['amount']:,.2f}, compared "
                    f"with the category average of "
                    f"Rs. {average:,.2f}."
                ),
            })

    return anomalies


def print_anomaly_report():
    anomalies = detect_spending_anomalies()

    if not anomalies:
        print("No unusual spending detected.")
        print("More transaction history will improve detection.")
        return

    print(f"Detected {len(anomalies)} unusual transactions:\n")

    for anomaly in anomalies:
        print(anomaly["message"])

