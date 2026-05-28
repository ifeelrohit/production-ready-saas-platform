from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

from app.core.audit import audit
from app.core.security import require_permissions

router = APIRouter(prefix="/uploads", tags=["uploads"])

ALLOWED_CONTENT_TYPES = {"application/pdf", "image/png", "image/jpeg"}
MAX_UPLOAD_BYTES = 5 * 1024 * 1024
UPLOAD_DIR = Path("/tmp/vyaparai_uploads")


@router.post("/secure")
async def secure_upload(file: UploadFile = File(...), user=Depends(require_permissions(["gst:*", "crm:write"]))):
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(status_code=400, detail="Only PDF, PNG, and JPEG uploads are allowed")

    data = await file.read()
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=400, detail="File size must be under 5 MB")

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    extension = Path(file.filename or "").suffix.lower()
    stored_name = f"{uuid4().hex}{extension}"
    target = UPLOAD_DIR / stored_name
    target.write_bytes(data)

    await audit("secure_upload", user["sub"], {"filename": file.filename, "stored_name": stored_name, "size": len(data)})
    return {"filename": file.filename, "stored_name": stored_name, "size": len(data), "status": "stored"}
