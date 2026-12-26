
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load feature dataset
dataset = pd.read_csv("data/url_features.csv")

# Separate features and labels
X = dataset.drop(columns=["label"])
y = dataset["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Save trained model
joblib.dump(model, "data/phishing_model.pkl")

print("Model saved successfully!")
print("File: data/phishing_model.pkl")
