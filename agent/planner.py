
import re

def classify_intent(question: str):
    """
    Classifies the user's question into one of the supported intents.
    """
    q = question.lower()
    if "revenue" in q and "budget" in q:
        return "revenue_vs_budget"
    elif "gross margin" in q:
        return "gross_margin_trend"
    elif "opex" in q and ("break down" in q or "breakdown" in q):
        return "opex_breakdown"
    elif "cash runway" in q:
        return "cash_runway"
    elif "ebitda" in q:
        return "ebitda_trend"
    else:
        return "unknown"

def extract_month(question: str):
    """
    Extracts a month (e.g., "June 2025") from the question and returns it
    in YYYY-MM format.
    """
    # Simple regex to find month and year
    match = re.search(r"(january|february|march|april|may|june|july|august|september|october|november|december)\s+(\d{4})", question.lower())
    if match:
        month_name = match.group(1)
        year = match.group(2)
        month_map = {
            "january": "01", "february": "02", "march": "03", "april": "04",
            "may": "05", "june": "06", "july": "07", "august": "08",
            "september": "09", "october": "10", "november": "11", "december": "12"
        }
        return f"{year}-{month_map[month_name]}"
    return None # Return None if no month is found

