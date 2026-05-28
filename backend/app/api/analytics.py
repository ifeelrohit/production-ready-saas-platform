from fastapi import APIRouter, Depends

from app.core.security import require_permissions
from app.db.mongo import db
from app.services.ai import business_insights
from app.services.localization import format_inr

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/command-center")
async def command_center(user=Depends(require_permissions(["analytics:read", "analytics:*"]))):
    business_id = user.get("business_id")
    invoices = await db.invoices.find({"business_id": business_id}).to_list(500)
    pending = [item for item in invoices if item.get("status") == "pending"]
    messages = await db.whatsappMessages.count_documents({"business_id": business_id})
    revenue = sum(item.get("grand_total", 0) for item in invoices)
    return {
        "revenue": revenue,
        "display_revenue": format_inr(revenue),
        "pending_invoices": len(pending),
        "gst_due_alerts": 3,
        "whatsapp_messages": messages,
        "team_productivity": 84,
        "ai_insights": business_insights(),
    }


@router.get("/conversion")
async def conversion(user=Depends(require_permissions(["analytics:read", "analytics:*"]))):
    return {"whatsapp_to_invoice": 31.4, "invoice_to_payment": 68.2, "avg_collection_days": 6.7}
