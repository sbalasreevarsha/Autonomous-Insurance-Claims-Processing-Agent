def route_claim(fields):
    missing = [k for k,v in fields.items() if v is None]

    description = (fields.get("description") or "").lower()
    est = fields.get("estimated_damage")

    if missing:
        return "Manual Review", "Mandatory fields missing"

    if any(word in description for word in ["fraud", "staged", "inconsistent"]):
        return "Investigation Flag", "Suspicious keywords found"

    if fields.get("claim_type") == "injury":
        return "Specialist Queue", "Injury related claim"

    if est and int(est) < 25000:
        return "Fast-track", "Low estimated damage"

    return "Standard Queue", "Meets normal processing conditions"
