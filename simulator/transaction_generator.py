import random
import csv
from datetime import datetime

transactions = []

for i in range(1, 11):

    transaction = {
        "transaction_id": f"TX{i:06d}",
        "timestamp": datetime.now().isoformat(),
        "sender_account": f"ACC{random.randint(1000, 1010)}",
        "receiver_account": f"ACC{random.randint(1011, 1020)}",
        "amount": random.randint(100, 10000),
        "transaction_type": "TRANSFER"
    }

    transactions.append(transaction)
    print(transaction)


with open("data/processed/transactions.csv", "w", newline="") as file:

    fieldnames = [
        "transaction_id",
        "timestamp",
        "sender_account",
        "receiver_account",
        "amount",
        "transaction_type"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(transactions)

print("\n10 transactions saved successfully!")


