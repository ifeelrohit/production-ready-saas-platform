from app.core.config import get_settings

settings = get_settings()


async def send_msg91_otp(mobile: str) -> dict:
    if settings.environment == "development":
        return {"provider": "MSG91", "status": "mocked", "otp": "123456"}
    return {"provider": "MSG91", "status": "queued"}


async def send_whatsapp_message(mobile: str, body: str, template_name: str | None = None) -> dict:
    provider = settings.whatsapp_provider.lower()
    return {
        "provider": "AiSensy" if provider == "aisensy" else "Gupshup",
        "status": "queued",
        "mobile": mobile,
        "template_name": template_name,
        "body": body,
    }


async def create_razorpay_payment_link(invoice: dict) -> dict:
    amount_paise = int(invoice["grand_total"] * 100)
    return {
        "provider": "Razorpay",
        "status": "created",
        "amount": amount_paise,
        "short_url": f"https://rzp.io/i/vyaparai-{invoice.get('invoice_number', 'demo')}",
    }
