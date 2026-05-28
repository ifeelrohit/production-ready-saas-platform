from fastapi import APIRouter, Depends

from app.core.security import require_permissions
from app.db.mongo import db

router = APIRouter(prefix="/subscriptions", tags=["subscriptions"])


@router.get("/current")
async def current_subscription(user=Depends(require_permissions(["billing:*", "analytics:read"]))):
    sub = await db.subscriptions.find_one({"business_id": user.get("business_id")})
    if not sub:
        return {"plan": "Growth Vyapar", "price": 999, "status": "trial", "currency": "INR"}
    return {**sub, "_id": str(sub["_id"])}
