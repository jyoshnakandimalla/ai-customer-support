import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# Training data
texts = [
    # Account
    "I cannot login to my account",
    "I forgot my password",
    "My account is locked",
    "I cannot access my account",
    "I am unable to login",
    "My password is not working",
    "I need to reset my password",
    "I cannot sign into my account",

    # Billing
    "My payment failed",
    "I was charged twice",
    "I need a refund",
    "There is a problem with my invoice",
    "My subscription payment is incorrect",
    "Why was I charged extra",
    "I have a billing problem",
    "My credit card payment failed",

    # Technical
    "The application keeps crashing",
    "The website is not working",
    "I am getting an error",
    "The application is very slow",
    "The system is not responding",
    "The website keeps crashing",
    "I found a technical error",
    "The app is not working",

    # Shipping
    "My order has not arrived",
    "My package is delayed",
    "Where is my order",
    "I have not received my delivery",
    "My shipment is late",
    "Where is my package",
    "My delivery has been delayed",
    "I want to track my order",

    # Product
    "The product is damaged",
    "I received the wrong product",
    "The product is defective",
    "I want to replace the product",
    "The product stopped working",
    "I received a damaged item",
    "I want to return the product",
    "The item I received is defective"
]


# -----------------------------------
# Labels
# -----------------------------------

labels = [
    # Account - 8
    "Account",
    "Account",
    "Account",
    "Account",
    "Account",
    "Account",
    "Account",
    "Account",

    # Billing - 8
    "Billing",
    "Billing",
    "Billing",
    "Billing",
    "Billing",
    "Billing",
    "Billing",
    "Billing",

    # Technical - 8
    "Technical",
    "Technical",
    "Technical",
    "Technical",
    "Technical",
    "Technical",
    "Technical",
    "Technical",

    # Shipping - 8
    "Shipping",
    "Shipping",
    "Shipping",
    "Shipping",
    "Shipping",
    "Shipping",
    "Shipping",
    "Shipping",

    # Product - 8
    "Product",
    "Product",
    "Product",
    "Product",
    "Product",
    "Product",
    "Product",
    "Product"
]

# Convert text into numbers using TF-IDF
vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english"
)

X = vectorizer.fit_transform(texts)


# Create Logistic Regression model
model = LogisticRegression(
    max_iter=1000
)


# Train model
model.fit(X, labels)


# Save model
with open("model.pkl", "wb") as file:
    pickle.dump(model, file)


# Save vectorizer
with open("vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)


print("--------------------------------")
print("Model trained successfully!")
print("--------------------------------")
print("Model saved as: model.pkl")
print("Vectorizer saved as: vectorizer.pkl")