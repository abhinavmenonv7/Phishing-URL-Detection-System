
import joblib
import pandas as pd

from feature_extraction import extract_features

# Load saved model
model = joblib.load("data/phishing_model.pkl")

print("\nPHISHING URL DETECTOR")
print("=" * 40)

url = input("\nEnter a URL to check: ").strip()

if not url:
    print("Please enter a URL.")
else:
    features = extract_features(url)
    features_df = pd.DataFrame([features])

    prediction = model.predict(features_df)[0]

    print("\nSCAN RESULT")
    print("-" * 40)

    if prediction == 1:
        print("WARNING: This URL looks suspicious!")
    else:
        print("This URL looks legitimate.")

    print("\nEXPLANATION / INDICATORS")
    print("-" * 40)

    reasons = []

    if features["has_https"] == 0:
        reasons.append("HTTPS is not used.")

    if features["has_ip"] == 1:
        reasons.append("URL contains an IP address.")

    if features["has_at_symbol"] == 1:
        reasons.append("URL contains an @ symbol.")

    if features["suspicious_keyword_count"] > 0:
        reasons.append(
            f"Found {features['suspicious_keyword_count']} suspicious keyword(s)."
        )

    if features["hyphen_count"] >= 2:
        reasons.append("URL contains multiple hyphens.")

    if features["subdomain_count"] >= 3:
        reasons.append("URL contains many subdomains.")

    if reasons:
        for reason in reasons:
            print("- " + reason)
    else:
        print("No warning indicators found by these basic checks.")

    print("\nEXTRACTED FEATURES")
    print("-" * 40)

    for feature, value in features.items():
        print(f"{feature}: {value}")

    print("\nScan completed!")
    print("Note: Indicators and predictions are not proof of malicious activity.")
