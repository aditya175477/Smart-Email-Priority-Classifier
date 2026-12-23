
import pandas as pd
import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from preprocess import clean_email


# Load dataset
data = pd.read_csv("dataset/emails.csv")

# Clean email messages
data["email"] = data["email"].apply(clean_email)

# Create model directory
os.makedirs("model", exist_ok=True)


# Function to train individual models
def train_classifier(X, y, model_name):

    classifier = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", MultinomialNB())
    ])

    classifier.fit(X, y)

    print(model_name, "model trained successfully!")

    return classifier


# Input and output data
X = data["email"]

# Train email classification model
email_model = train_classifier(
    X,
    data["label"],
    "Email Classification"
)

# Train category model
category_model = train_classifier(
    X,
    data["category"],
    "Email Category"
)

# Train priority model
priority_model = train_classifier(
    X,
    data["priority"],
    "Priority Prediction"
)


# Save all models
models = {
    "email_model": email_model,
    "category_model": category_model,
    "priority_model": priority_model
}

joblib.dump(models, "model/email_classifier.pkl")

print("\nAll models trained successfully!")

print("Models saved in model/email_classifier.pkl")
