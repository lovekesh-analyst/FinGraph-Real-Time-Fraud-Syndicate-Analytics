import pandas as pd

INPUT_FILE = "data/raw/PS_20174392719_1491204439457_log.csv"
OUTPUT_FILE = "data/processed/paysim_sample.csv"

print("Loading PaySim dataset...")

df = pd.read_csv(INPUT_FILE, nrows=100000)

print("Dataset loaded successfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nColumn names:")
print(df.columns.tolist())

print("\nFraud distribution:")
print(df["isFraud"].value_counts())

# Save sample
df.to_csv(OUTPUT_FILE, index=False)

print("\nSample dataset saved to:")
print(OUTPUT_FILE)
