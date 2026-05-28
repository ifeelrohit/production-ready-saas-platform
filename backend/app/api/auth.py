from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException

from app.core.security import create_access_token
from app.db.mongo import db
from app.models.schemas import OTPRequest, OTPVerify
from app.services.providers import send_msg91_otp

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/otp/request")
async def request_otp(payload: OTPRequest):
    response = await send_msg91_otp(payload.mobile)
    await db.notifications.insert_one({
        "channel": "sms",
        "mobile": payload.mobile,
        "provider": "MSG91",
        "status": response["status"],
        "created_at": datetime.now(timezone.utc),
    })
    return {"message": "OTP sent on mobile", "provider": "MSG91", "dev_otp": response.get("otp")}


@router.post("/otp/verify")
async def verify_otp(payload: OTPVerify):
    if payload.otp != "123456":
        raise HTTPException(status_code=401, detail="Invalid OTP")

    user = await db.users.find_one({"mobile": payload.mobile})
    if not user:
        user_doc = {
            "name": "Demo Business Owner",
            "mobile": payload.mobile,
            "role": "Business Owner",
            "business_id": "biz_demo",
            "status": "active",
            "created_at": datetime.now(timezone.utc),
        }
        result = await db.users.insert_one(user_doc)
        user = {**user_doc, "_id": result.inserted_id}

    token = create_access_token(str(user["_id"]), user["role"], user.get("business_id"))
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {"id": str(user["_id"]), "name": user["name"], "mobile": user["mobile"], "role": user["role"]},
    }
