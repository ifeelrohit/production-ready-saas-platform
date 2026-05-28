from datetime import datetime, timezone
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException

from app.core.security import require_permissions
from app.db.mongo import db
from app.models.schemas import CustomerCreate
from app.services.ai import lead_score

router = APIRouter(prefix="/crm", tags=["crm"])


def serialize(doc: dict) -> dict:
    return {**doc, "_id": str(doc["_id"])}


@router.get("/customers")
async def list_customers(user=Depends(require_permissions(["crm:read"]))):
    customers = await db.customers.find({"business_id": user.get("business_id")}).to_list(100)
    return [serialize(item) for item in customers]


@router.post("/customers")
async def create_customer(payload: CustomerCreate, user=Depends(require_permissions(["crm:write"]))):
    doc = payload.model_dump()
    doc.update({"business_id": user.get("business_id"), "created_at": datetime.now(timezone.utc)})
    result = await db.customers.insert_one(doc)
    return {**doc, "_id": str(result.inserted_id)}


@router.get("/customers/{customer_id}/ai-score")
async def customer_ai_score(customer_id: str, user=Depends(require_permissions(["crm:read"]))):
    customer = await db.customers.find_one({"_id": ObjectId(customer_id), "business_id": user.get("business_id")})
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    messages = await db.whatsappMessages.find({"customer_id": customer_id}).to_list(50)
    invoices = await db.invoices.find({"customer_id": customer_id}).to_list(20)
    return lead_score(customer, messages, invoices)
