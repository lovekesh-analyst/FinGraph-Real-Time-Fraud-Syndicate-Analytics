import pandas as pd

INPUT_FILE = "data/processed/paysim_sample.csv"
OUTPUT_FILE = "data/processed/graph_transactions.csv"

print("Loading processed PaySim data...")

df = pd.read_csv(INPUT_FILE)

# Select columns needed for our financial graph
graph_df = df[
    [
        "step",
        "type",
        "amount",
        "nameOrig",
        "nameDest",
        "isFraud"
    ]
].copy()

# Rename columns to make the graph meaning clearer
graph_df.rename(
    columns={
        "nameOrig": "sender",
        "nameDest": "receiver"
    },
    inplace=True
)

print("Graph data prepared successfully!")

print("\nColumns:")
print(graph_df.columns.tolist())

print("\nFirst 5 transactions:")
print(graph_df.head())

# Save graph-ready data
graph_df.to_csv(OUTPUT_FILE, index=False)

print("\nGraph data saved to:")
print(OUTPUT_FILE)