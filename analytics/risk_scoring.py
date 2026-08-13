import pandas as pd

INPUT_FILE = "data/processed/graph_transactions.csv"
OUTPUT_FILE = "data/processed/risk_scored_transactions.csv"

print("Loading graph transactions...")

df = pd.read_csv(INPUT_FILE)

# Start every transaction with risk score 0
df["risk_score"] = 0

# Signal 1: Known fraudulent transaction
df.loc[df["isFraud"] == 1, "risk_score"] += 60

# Signal 2: High-value transaction
df.loc[df["amount"] >= 1000000, "risk_score"] += 20

# Signal 3: Transaction type
df.loc[
    df["type"].isin(["TRANSFER", "CASH_OUT"]),
    "risk_score"
] += 10

# Convert score into a risk category
def classify_risk(score):
    if score >= 70:
        return "HIGH"
    elif score >= 30:
        return "MEDIUM"
    else:
        return "LOW"

df["risk_level"] = df["risk_score"].apply(classify_risk)

print("\nRisk level distribution:")
print(df["risk_level"].value_counts())

print("\nHighest-risk transactions:")
print(
    df[
        [
            "sender",
            "receiver",
            "type",
            "amount",
            "isFraud",
            "risk_score",
            "risk_level"
        ]
    ]
    .sort_values("risk_score", ascending=False)
    .head(10)
)

df.to_csv(OUTPUT_FILE, index=False)

print("\nRisk-scored data saved to:")
print(OUTPUT_FILE)
