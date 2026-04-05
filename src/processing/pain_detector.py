PAIN_KEYWORDS = [
    "problem",
    "issue",
    "struggling",
    "expensive",
    "cost",
    "slow",
    "performance",
    "error",
    "migration",
    "scaling",
    "difficult",
    "frustrating"
]

def detect_pain(text: str):
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in PAIN_KEYWORDS)