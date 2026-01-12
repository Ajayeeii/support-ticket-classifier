import random
import pandas as pd

# -----------------------------
# Ticket templates
# -----------------------------
categories = {
    "Billing": {
        "subjects": [
            "Charged twice", "Refund not received", "Invoice issue",
            "Unexpected charge", "Billing discrepancy"
        ],
        "descriptions": [
            "I was charged twice for my subscription this month",
            "The refund has not been processed yet",
            "There is an incorrect amount on my invoice",
            "I see an unexpected charge on my credit card",
            "Billing amount does not match the plan"
        ],
        "priority": ["High", "Urgent"]
    },

    "Account": {
        "subjects": [
            "Cannot login", "Password reset failed", "Account locked",
            "Email verification issue", "Login error"
        ],
        "descriptions": [
            "I cannot log into my account even after resetting my password",
            "The password reset link is not working",
            "My account got locked after multiple attempts",
            "Email verification link has expired",
            "Login page throws an error"
        ],
        "priority": ["Medium", "High"]
    },

    "Technical": {
        "subjects": [
            "App crash", "System error", "File upload failed",
            "Performance issue", "Server timeout"
        ],
        "descriptions": [
            "The application crashes when I upload files",
            "I keep getting a system error message",
            "File uploads are failing repeatedly",
            "The system is very slow today",
            "Server times out during operations"
        ],
        "priority": ["High", "Urgent"]
    },

    "Feature Request": {
        "subjects": [
            "Add dark mode", "New integration request",
            "Improve dashboard", "Export feature request",
            "UI enhancement"
        ],
        "descriptions": [
            "Please add a dark mode to the application",
            "We need integration with another platform",
            "Dashboard could be more user-friendly",
            "Add option to export reports",
            "Improve UI responsiveness"
        ],
        "priority": ["Low", "Medium"]
    },

    "General Inquiry": {
        "subjects": [
            "How to use feature", "Pricing question",
            "Plan details", "Documentation request",
            "Usage clarification"
        ],
        "descriptions": [
            "I want to understand how this feature works",
            "Can you explain the pricing plans",
            "What is included in this subscription",
            "Where can I find the documentation",
            "Need clarification on usage limits"
        ],
        "priority": ["Low", "Medium"]
    }
}

# -----------------------------
# Ticket generator
# -----------------------------
def generate_ticket(ticket_id):
    category = random.choice(list(categories.keys()))
    data = categories[category]

    subject = random.choice(data["subjects"])
    description = random.choice(data["descriptions"])
    priority = random.choice(data["priority"])

    # Add realism / noise
    if random.random() < 0.3:
        description += " Please help as soon as possible."
    if random.random() < 0.2:
        description += " This is affecting our business."

    return {
        "ticket_id": ticket_id,
        "subject": subject,
        "description": description,
        "category": category,
        "priority": priority
    }

# -----------------------------
# Generate dataset
# -----------------------------
tickets = []

for i in range(1, 1501):
    tickets.append(generate_ticket(i))

df = pd.DataFrame(tickets)

# -----------------------------
# Save dataset
# -----------------------------
df.to_csv("data/raw/tickets.csv", index=False)

print("✅ Dataset created successfully!")
print("Shape:", df.shape)
print("\nCategory distribution:")
print(df["category"].value_counts())
print("\nPriority distribution:")
print(df["priority"].value_counts())
