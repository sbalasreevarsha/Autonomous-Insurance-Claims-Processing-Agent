import re

def extract_fields(text):
    fields = {}

    patterns = {
        "policy_number": r"POLICY NUMBER\s*[:\-]?\s*(\w+)",
        "policyholder_name": r"NAME OF INSURED.*?\n([A-Za-z ]+)",
        "date_of_loss": r"DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})",
        "time_of_loss": r"TIME.*?(AM|PM)?",
        "location": r"LOCATION OF LOSS\s*(.*)",
        "description": r"DESCRIPTION OF ACCIDENT\s*(.*)",
        "estimated_damage": r"ESTIMATE AMOUNT\s*[:\-]?\s*(\d+)",
        "claim_type": r"CLAIM TYPE\s*[:\-]?\s*(\w+)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        fields[key] = match.group(1) if match else None

    return fields
