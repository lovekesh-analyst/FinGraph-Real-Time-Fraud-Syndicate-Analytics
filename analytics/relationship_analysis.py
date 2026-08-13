import pandas as pd

INPUT_FILE = "data/processed/graph_transactions.csv"

print("Loading graph transactions...")

df = pd.read_csv(INPUT_FILE)

# Find repeated sender → receiver relationships
relationships = (
    df.groupby(["sender", "receiver"])
    .agg(
        transaction_count=("amount", "count"),
        total_amount=("amount", "sum"),
        average_amount=("amount", "mean"),
        fraud_transactions=("isFraud", "sum")
    )
    .reset_index()
)

# Sort by number of transactions
relationships = relationships.sort_values(
    "transaction_count",
    ascending=False
)

print("\nTop 10 repeated account relationships:")
print(relationships.head(10))

print("\nTop 10 relationships involving fraud:")
fraud_relationships = relationships[
    relationships["fraud_transactions"] > 0
]

print(
    fraud_relationships
    .sort_values(
        "fraud_transactions",
        ascending=False
    )
    .head(10)
)
