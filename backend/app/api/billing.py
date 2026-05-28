from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException

from app.core.security import require_permissions
from app.db.mongo import db
from app.services.providers import create_razorpay_payment_link

router = APIRouter(prefix="/billing", tags=["billing"])


@router.post("/invoices/{invoice_id}/payment-link")
async def payment_link(invoice_id: str, user=Depends(require_permissions(["billing:*", "gst:*"]))):
    invoice = await db.invoices.find_one({"_id": ObjectId(invoice_id), "business_id": user.get("business_id")})
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    link = await create_razorpay_payment_link(invoice)
    await db.payments.insert_one({
        "invoice_id": invoice_id,
        "business_id": user.get("business_id"),
        "provider": "Razorpay",
        "status": "link_created",
        "amount": invoice["grand_total"],
        "link": link["short_url"],
    })
    return link


@router.get("/plans")
async def plans():
    return [
        {"name": "Starter Vyapar", "price": 499, "currency": "INR", "features": ["WhatsApp inbox", "GST invoices", "1000 messages"]},
        {"name": "Growth Vyapar", "price": 999, "currency": "INR", "features": ["AI replies", "Broadcasts", "Razorpay links"]},
        {"name": "Scale Vyapar", "price": 2499, "currency": "INR", "features": ["Team workflows", "Analytics", "Priority support"]},
    ]
