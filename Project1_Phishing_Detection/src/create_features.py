
import pandas as pd
from feature_extraction import extract_features

# Load URL dataset
dataset = pd.read_csv("data/urls.csv")

feature_rows = []

# Extract features from every URL
for _, row in dataset.iterrows():
    features = extract_features(row["url"])
    features["label"] = row["label"]
    feature_rows.append(features)

# Convert extracted features into a DataFrame
features_df = pd.DataFrame(feature_rows)

# Save the feature dataset
features_df.to_csv("data/url_features.csv", index=False)

print("\nURL FEATURE DATASET CREATED")
print("-" * 40)
print(features_df.head())
print("\nDataset shape:", features_df.shape)
print("\nSaved to data/url_features.csv")
