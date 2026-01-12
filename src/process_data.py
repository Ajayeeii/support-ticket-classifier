import pandas as pd
from preprocessing import clean_text

# -----------------------------
# Load raw data
# -----------------------------
INPUT_PATH = "data/raw/tickets.csv"
OUTPUT_PATH = "data/processed/tickets_processed.csv"

print("Loading dataset...")
df = pd.read_csv(INPUT_PATH)

# -----------------------------
# Combine text fields
# -----------------------------
df["text"] = df["subject"] + " " + df["description"]

# -----------------------------
# Apply preprocessing
# -----------------------------
print("Preprocessing text (this may take a minute)...")
df["clean_text"] = df["text"].apply(clean_text)

# -----------------------------
# Save processed data
# -----------------------------
df.to_csv(OUTPUT_PATH, index=False)

print("✅ Processed data saved to:", OUTPUT_PATH)
print("Dataset shape:", df.shape)
