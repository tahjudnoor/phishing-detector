import re
from urllib.parse import urlparse

def extract_features(url):
    features = {}

    parsed = urlparse(url)
    hostname = parsed.netloc
    path = parsed.path

    # Feature 1: URL Length
    features['URL_Length'] = len(url)

    # Feature 2: Have '@' symbol
    features['Have_At_Symbol'] = 1 if '@' in url else 0

    # Feature 3: Use of '-' in domain
    features['Prefix_Suffix'] = 1 if '-' in hostname else 0

    # Feature 4: HTTPS token in domain name
    features['HTTPS_in_domain'] = 1 if 'https' in hostname else 0

    # Feature 5: Count of subdomains
    features['Subdomain_Count'] = hostname.count('.')

    return list(features.values())
