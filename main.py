import json
from extractor import extract_fields
from router import route_claim

with open("data/sample2.txt") as f:
    text = f.read()

fields = extract_fields(text)
route, reason = route_claim(fields)

missing = [k for k,v in fields.items() if v is None]

output = {
    "extractedFields": fields,
    "missingFields": missing,
    "recommendedRoute": route,
    "reasoning": reason
}

print(json.dumps(output, indent=2))
