from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return "AI Customer Support Backend is Running"


@app.route("/create-ticket", methods=["POST"])
def create_ticket():
    data = request.get_json()

    subject = data.get("subject", "")
    description = data.get("description", "")

    if not subject or not description:
        return jsonify({
            "message": "Subject and description are required"
        }), 400

    # Temporary classification
    # We will connect your Logistic Regression model later.
    text = (subject + " " + description).lower()

    if "payment" in text or "money" in text or "refund" in text:
        category = "Payment"
        priority = "High"

    elif "login" in text or "password" in text or "account" in text:
        category = "Account"
        priority = "Medium"

    elif "delivery" in text or "order" in text:
        category = "Delivery"
        priority = "Medium"

    elif "crash" in text or "error" in text or "technical" in text:
        category = "Technical Support"
        priority = "High"

    else:
        category = "General"
        priority = "Medium"

    return jsonify({
        "message": "Ticket created successfully!",
        "category": category,
        "priority": priority,
        "subject": subject,
        "description": description
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)