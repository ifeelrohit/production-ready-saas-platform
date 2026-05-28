from datetime import datetime, timezone
from app.db.mongo import db


async def audit(action: str, actor: str, payload: dict):
    await db.auditLogs.insert_one({
        "action": action,
        "actor": actor,
        "payload": payload,
        "created_at": datetime.now(timezone.utc),
    })
