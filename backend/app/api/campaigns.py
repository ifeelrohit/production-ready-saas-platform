from datetime import datetime, timezone
from fastapi import APIRouter, Depends

from app.core.security import require_permissions
from app.db.mongo import db
from app.models.schemas import CampaignCreate

router = APIRouter(prefix="/campaigns", tags=["campaigns"])


@router.get("")
async def list_campaigns(user=Depends(require_permissions(["campaigns:*"]))):
    docs = await db.campaigns.find({"business_id": user.get("business_id")}).to_list(100)
    return [{**item, "_id": str(item["_id"])} for item in docs]


@router.post("")
async def create_campaign(payload: CampaignCreate, user=Depends(require_permissions(["campaigns:*"]))):
    doc = payload.model_dump()
    doc.update({"business_id": user.get("business_id"), "status": "draft", "created_at": datetime.now(timezone.utc)})
    result = await db.campaigns.insert_one(doc)
    return {**doc, "_id": str(result.inserted_id)}
