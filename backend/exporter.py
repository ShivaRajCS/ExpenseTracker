
import csv

from backend.transactions import get_transactions


def export_transactions(file_path):

    transactions = get_transactions()

    with open(
        file_path,
        mode="w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        # Write column headings
        writer.writerow([
            "ID",
            "Title",
            "Amount",
            "Category",
            "Type",
            "Date"
        ])

        # Write transaction records
        writer.writerows(transactions)

    return len(transactions)


if __name__ == "__main__":

    count = export_transactions("transactions.csv")

    print(f"Exported {count} transactions successfully!")
