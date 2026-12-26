
import streamlit as st
import joblib
import pandas as pd

from src.feature_extraction import extract_features

# Load model
model = joblib.load("data/phishing_model.pkl")

# Page settings
st.set_page_config(
    page_title="Phishing URL Detector",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Phishing URL Detection System")
st.write("Enter a URL to check its suspicious characteristics.")

# URL input
url = st.text_input(
    "Enter URL",
    placeholder="https://example.com"
)

if st.button("Scan URL"):
    if not url.strip():
        st.warning("Please enter a URL.")
    else:
        features = extract_features(url.strip())
        features_df = pd.DataFrame([features])

        prediction = model.predict(features_df)[0]

        st.subheader("Scan Result")

        if prediction == 1:
            st.error("⚠️ This URL looks suspicious!")
        else:
            st.success("✅ This URL looks legitimate.")

        st.subheader("Explanation / Indicators")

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
                st.write("•", reason)
        else:
            st.write("No warning indicators found by these basic checks.")

        st.subheader("Extracted URL Features")
        st.dataframe(
            pd.DataFrame(
                list(features.items()),
                columns=["Feature", "Value"]
            ),
            use_container_width=True
        )

        st.caption(
            "Educational prototype only. A prediction is not proof "
            "that a URL is safe or malicious."
        )
