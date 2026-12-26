
import pandas as pd

# Load the URL dataset
dataset = pd.read_csv("data/urls.csv")

print("\nPHISHING URL DATASET")
print("-" * 40)

# Display first five records
print("\nFirst five URLs:")
print(dataset.head())

# Display dataset information
print("\nDataset Information:")
print(dataset.info())

# Count legitimate and phishing examples
print("\nClass Distribution:")
print(dataset["label"].value_counts())

# Check missing values
print("\nMissing Values:")
print(dataset.isnull().sum())

print("\nDataset verification completed!")
