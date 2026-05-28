def lead_score(customer: dict, messages: list[dict], invoices: list[dict]) -> dict:
    score = 42
    if customer.get("gstin"):
        score += 12
    if any("price" in item.get("body", "").lower() or "quote" in item.get("body", "").lower() for item in messages):
        score += 18
    if invoices:
        score += 16
    score = min(score, 98)
    return {
        "score": score,
        "intent": "High purchase intent" if score >= 70 else "Needs nurturing",
        "next_action": "Send GST-ready quote on WhatsApp" if score >= 70 else "Schedule follow-up reminder",
    }


def smart_replies(customer_name: str) -> list[str]:
    return [
        f"Namaste {customer_name}, sharing the GST invoice and Razorpay payment link now.",
        "I can confirm dispatch once payment is received. Would UPI be convenient?",
        "We can arrange delivery this week. Should I reserve this order for you?",
    ]


def business_insights() -> list[dict]:
    return [
        {"title": "Collections priority", "detail": "18 invoices above 7 days overdue need WhatsApp reminders today."},
        {"title": "GST readiness", "detail": "April GSTR summary is 92% reconciled; 6 payments need matching."},
        {"title": "Revenue prediction", "detail": "Current WhatsApp pipeline can close around ₹8,40,000 this month."},
    ]
