import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report

# -----------------------------
# Load processed data
# -----------------------------
DATA_PATH = "data/processed/tickets_processed.csv"

print("Loading processed dataset...")
df = pd.read_csv(DATA_PATH)

X = df["clean_text"]
y = df["priority"]

# -----------------------------
# Train / Test split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# -----------------------------
# Build ML pipeline
# -----------------------------
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=10000,
        min_df=2
    )),
    ("clf", LinearSVC())
])

# -----------------------------
# Train model
# -----------------------------
print("Training priority classifier...")
pipeline.fit(X_train, y_train)

# -----------------------------
# Evaluate model
# -----------------------------
print("\nPriority Classification Report:")
y_pred = pipeline.predict(X_test)
print(classification_report(y_test, y_pred))

# -----------------------------
# Save model
# -----------------------------
MODEL_PATH = "models/priority_model.pkl"
joblib.dump(pipeline, MODEL_PATH)

print(f"\n✅ Priority model saved to {MODEL_PATH}")
