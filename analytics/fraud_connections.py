import pandas as pd

INPUT_FILE = "data/processed/graph_transactions.csv"

print("Loading graph transactions...")

df = pd.read_csv(INPUT_FILE)

# Get fraudulent transactions
fraud_df = df[df["isFraud"] == 1].copy()

print("Total fraudulent transactions:", len(fraud_df))

# Fraudulent senders
fraud_senders = (
    fraud_df.groupby("sender")["receiver"]
    .nunique()
    .sort_values(ascending=False)
)

# Fraudulent receivers
fraud_receivers = (
    fraud_df.groupby("receiver")["sender"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nTop accounts involved in fraudulent transactions as senders:")
print(fraud_senders.head(10))

print("\nTop accounts involved in fraudulent transactions as receivers:")
print(fraud_receivers.head(10))