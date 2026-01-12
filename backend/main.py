from fastapi import FastAPI
import joblib

from backend.schemas import TicketRequest

# -----------------------------
# Initialize app
# -----------------------------
app = FastAPI(
    title="Support Ticket Classifier API",
    description="Classifies support tickets by category and priority using classic NLP + ML",
    version="1.0"
)

# -----------------------------
# Load models
# -----------------------------
CATEGORY_MODEL_PATH = "models/category_model.pkl"
PRIORITY_MODEL_PATH = "models/priority_model.pkl"

category_model = joblib.load(CATEGORY_MODEL_PATH)
priority_model = joblib.load(PRIORITY_MODEL_PATH)

# -----------------------------
# Prediction endpoint
# -----------------------------
@app.post("/predict")
def predict_ticket(ticket: TicketRequest):
    text = ticket.subject + " " + ticket.description

    category = category_model.predict([text])[0]
    priority = priority_model.predict([text])[0]

    return {
        "predicted_category": category,
        "predicted_priority": priority
    }
