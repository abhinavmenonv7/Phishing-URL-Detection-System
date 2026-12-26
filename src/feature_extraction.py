
"""
Project 1: Phishing URL Detection System
Module: URL Feature Extraction

This program extracts numerical characteristics
from a URL. It does not visit or open the URL.
"""

import re
import ipaddress
from urllib.parse import urlsplit


SUSPICIOUS_KEYWORDS = [
    "login",
    "verify",
    "update",
    "secure",
    "account",
    "banking",
    "password",
    "signin",
    "confirm",
    "suspended"
]


def extract_features(url):

    url = url.strip()

    if not url:
        raise ValueError("Please enter a URL.")

    # Assume HTTP when the scheme is missing.
    if "://" not in url:
        url = "http://" + url

    parsed = urlsplit(url)

    hostname = parsed.hostname or ""

    if not hostname:
        raise ValueError("Invalid URL: hostname not found.")

    # Check whether hostname is an IP address.
    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    # Count subdomains (approximation).
    domain_parts = hostname.split(".")

    if has_ip:
        subdomain_count = 0
    else:
        subdomain_count = max(0, len(domain_parts) - 2)

    # Count suspicious keywords.
    url_lower = url.lower()

    keyword_count = sum(
        1 for word in SUSPICIOUS_KEYWORDS
        if word in url_lower
    )

    # Count digits.
    digit_count = sum(char.isdigit() for char in url)

    # Count special characters.
    special_count = sum(
        not char.isalnum() for char in url
    )

    # Extract numerical features.
    features = {

        "url_length": len(url),

        "hostname_length": len(hostname),

        "dot_count": url.count("."),

        "has_https": int(parsed.scheme.lower() == "https"),

        "has_ip": has_ip,

        "has_at_symbol": int("@" in url),

        "hyphen_count": url.count("-"),

        "digit_count": digit_count,

        "special_count": special_count,

        "subdomain_count": subdomain_count,

        "suspicious_keyword_count": keyword_count,

        "path_length": len(parsed.path),

        "query_length": len(parsed.query),

        "has_punycode": int("xn--" in hostname.lower()),

        "has_port": int(parsed.port is not None)
    }

    return features


if __name__ == "__main__":

    test_url = "http://example-login-security.test"

    print("\nPHISHING URL FEATURE EXTRACTION")
    print("-" * 40)

    print("Testing URL:", test_url)

    results = extract_features(test_url)

    print("\nExtracted Features:")

    for feature, value in results.items():
        print(f"{feature}: {value}")

    print("\nFeature extraction completed!")
