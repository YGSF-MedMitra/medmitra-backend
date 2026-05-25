import json

with open("app/data/emergency_keywords.json", "r") as f:
    emergency_keywords = json.load(f)

def detect_emergency(query):

    query = query.lower()

    for keyword in emergency_keywords:

        if keyword in query:

            return {
                "emergency": True,
                "warning": "Seek immediate medical attention"
            }

    return {
        "emergency": False
    }