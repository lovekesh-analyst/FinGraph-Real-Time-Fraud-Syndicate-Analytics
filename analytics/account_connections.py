import pandas as pd

INPUT_FILE = "data/processed/graph_transactions.csv"

print("Loading graph transactions...")

df = pd.read_csv(INPUT_FILE)

# Count outgoing connections for each sender
outgoing = (
    df.groupby("sender")["receiver"]
    .nunique()
    .sort_values(ascending=False)
)

# Count incoming connections for each receiver
incoming = (
    df.groupby("receiver")["sender"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nTop 10 accounts sending money to different accounts:")
print(outgoing.head(10))

print("\nTop 10 accounts receiving money from different accounts:")
print(incoming.head(10))