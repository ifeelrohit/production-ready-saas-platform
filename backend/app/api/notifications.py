from fastapi import APIRouter, Depends

from app.core.security import require_permissions
from app.db.mongo import db

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("")
async def notifications(user=Depends(require_permissions(["crm:read", "analytics:read"]))):
    docs = await db.notifications.find({}).sort("created_at", -1).to_list(50)
    return [{**item, "_id": str(item["_id"])} for item in docs]
