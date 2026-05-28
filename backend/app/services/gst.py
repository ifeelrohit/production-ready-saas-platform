from app.services.localization import format_inr


def calculate_invoice(items: list[dict], seller_state: str, place_of_supply: str) -> dict:
    interstate = seller_state.lower() != place_of_supply.lower()
    subtotal = 0.0
    tax_total = 0.0
    lines = []

    for item in items:
        taxable = item["quantity"] * item["rate"]
        tax = taxable * item["gst_rate"] / 100
        subtotal += taxable
        tax_total += tax
        lines.append({**item, "taxable_value": taxable, "tax_amount": tax, "total": taxable + tax})

    if interstate:
        taxes = {"igst": tax_total, "cgst": 0, "sgst": 0}
    else:
        taxes = {"igst": 0, "cgst": tax_total / 2, "sgst": tax_total / 2}

    grand_total = subtotal + tax_total
    return {
        "items": lines,
        "subtotal": subtotal,
        "taxes": taxes,
        "tax_total": tax_total,
        "grand_total": grand_total,
        "display_total": format_inr(grand_total),
    }
