from datetime import datetime, timezone
from bson import ObjectId
from fastapi import APIRouter, Depends

from app.core.security import require_permissions
from app.db.mongo import db
from app.models.schemas import WhatsAppMessageCreate
from app.services.ai import smart_replies
from app.services.providers import send_whatsapp_message

router = APIRouter(prefix="/whatsapp", tags=["whatsapp"])


@router.get("/inbox")
async def inbox(user=Depends(require_permissions(["whatsapp:*", "crm:read"]))):
    messages = await db.whatsappMessages.find({"business_id": user.get("business_id")}).sort("created_at", -1).to_list(100)
    return [{**item, "_id": str(item["_id"])} for item in messages]


@router.post("/messages")
async def send_message(payload: WhatsAppMessageCreate, user=Depends(require_permissions(["whatsapp:*"]))):
    customer = await db.customers.find_one({"_id": ObjectId(payload.customer_id)}) or {}
    response = await send_whatsapp_message(customer.get("mobile", ""), payload.body, payload.template_name)
    doc = payload.model_dump()
    doc.update({
        "business_id": user.get("business_id"),
        "provider": response["provider"],
        "status": response["status"],
        "created_at": datetime.now(timezone.utc),
    })
    result = await db.whatsappMessages.insert_one(doc)
    return {**doc, "_id": str(result.inserted_id)}


@router.get("/customers/{customer_name}/smart-replies")
async def replies(customer_name: str, user=Depends(require_permissions(["whatsapp:*", "crm:read"]))):
    return {"suggestions": smart_replies(customer_name)}


@router.get("/templates")
async def templates(user=Depends(require_permissions(["whatsapp:*", "campaigns:*"]))):
    return [
        {"name": "gst_invoice_ready", "language": "en", "category": "utility"},
        {"name": "payment_reminder_upi", "language": "en", "category": "utility"},
        {"name": "stock_arrival_broadcast", "language": "en", "category": "marketing"},
    ]
