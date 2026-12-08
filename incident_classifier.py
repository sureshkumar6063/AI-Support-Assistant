
import re

RULES = {
    "Authentication / SSO": [
        "saml", "oauth", "ldap", "login",
        "authentication", "unauthorized",
        "certificate", "identity provider",
        "idp", "acs url", "single sign-on"
    ],

    "Database": [
        "database", "sql", "sqlstate",
        "connection pool", "deadlock",
        "query timeout", "db connection",
        "missing record", "duplicate record"
    ],

    "API": [
        "api", "rest", "endpoint", "http 400",
        "http 401", "http 403", "http 404",
        "http 500", "http 502", "http 504",
        "json", "postman", "response code"
    ],

    "Networking": [
        "dns", "tcp", "udp", "firewall",
        "proxy", "port", "network",
        "connection refused", "packet loss"
    ],

    "Application": [
        "application crash", "exception",
        "blank page", "http 500",
        "service unavailable", "application error"
    ]
}


def classify_incident(description):

    text = description.lower()
    scores = {}

    for category, keywords in RULES.items():

        score = 0

        for keyword in keywords:

            if keyword in text:
                score += 1

        scores[category] = score

    best_category = max(scores, key=scores.get)
    best_score = scores[best_category]

    if best_score == 0:
        return {
            "category": "Unclassified",
            "confidence": "Low",
            "scores": scores
        }

    confidence = (
        "High" if best_score >= 2
        else "Moderate"
    )

    return {
        "category": best_category,
        "confidence": confidence,
        "scores": scores
    }


if __name__ == "__main__":

    test_cases = [
        "SAML authentication failed during user login",
        "Database connection pool exhausted",
        "REST API returns HTTP 504",
        "DNS resolution failed for application server",
        "Application crash with unexpected exception"
    ]

    for test in test_cases:

        result = classify_incident(test)

        print("\nIncident:", test)
        print("Category:", result["category"])
        print("Confidence:", result["confidence"])
        print("Scores:", result["scores"])
