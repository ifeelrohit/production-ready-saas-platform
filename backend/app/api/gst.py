from datetime import datetime, timezone
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException

from app.core.security import require_permissions
from app.db.mongo import db
from app.models.schemas import InvoiceCreate
from app.services.gst import calculate_invoice

router = APIRouter(prefix="/gst", tags=["gst"])


@router.post("/invoices")
async def create_invoice(payload: InvoiceCreate, user=Depends(require_permissions(["gst:*", "billing:*"]))):
    customer = await db.customers.find_one({"_id": ObjectId(payload.customer_id)})
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    invoice_count = await db.invoices.count_documents({"business_id": user.get("business_id")})
    invoice_number = f"VAI/{datetime.now().year}/{invoice_count + 1:04d}"
    calc = calculate_invoice([item.model_dump() for item in payload.items], "Madhya Pradesh", payload.place_of_supply)
    doc = {
        **payload.model_dump(),
        **calc,
        "invoice_number": invoice_number,
        "business_id": user.get("business_id"),
        "status": "pending",
        "created_at": datetime.now(timezone.utc),
    }
    result = await db.invoices.insert_one(doc)
    return {**doc, "_id": str(result.inserted_id)}


@router.get("/invoices")
async def invoices(user=Depends(require_permissions(["gst:*", "billing:*"]))):
    docs = await db.invoices.find({"business_id": user.get("business_id")}).sort("created_at", -1).to_list(100)
    return [{**item, "_id": str(item["_id"])} for item in docs]


@router.get("/reports/monthly")
async def monthly_report(user=Depends(require_permissions(["gst:*", "analytics:read"]))):
    invoices = await db.invoices.find({"business_id": user.get("business_id")}).to_list(500)
    taxable = sum(item.get("subtotal", 0) for item in invoices)
    tax = sum(item.get("tax_total", 0) for item in invoices)
    return {"period": "current_month", "taxable_value": taxable, "gst_payable": tax, "invoice_count": len(invoices)}
