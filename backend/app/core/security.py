from datetime import datetime, timedelta, timezone
from typing import Iterable

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

from app.core.config import get_settings

settings = get_settings()
bearer = HTTPBearer()

ROLE_PERMISSIONS = {
    "Super Admin": {"*"},
    "Business Owner": {"crm:*", "gst:*", "billing:*", "analytics:*", "team:*", "campaigns:*"},
    "Sales Manager": {"crm:*", "whatsapp:*", "campaigns:*", "analytics:read"},
    "Sales Executive": {"crm:read", "crm:write", "whatsapp:*"},
    "Accountant": {"gst:*", "billing:*", "analytics:read"},
}


def create_access_token(subject: str, role: str, business_id: str | None = None) -> str:
    expires = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    payload = {"sub": subject, "role": role, "business_id": business_id, "exp": expires}
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
    except JWTError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid session") from exc


async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer)) -> dict:
    return decode_token(credentials.credentials)


def require_permissions(required: Iterable[str]):
    async def dependency(user: dict = Depends(get_current_user)) -> dict:
        role = user.get("role", "")
        permissions = ROLE_PERMISSIONS.get(role, set())
        if "*" in permissions or any(item in permissions for item in required):
            return user
        prefixes = [item.replace("*", "") for item in permissions if item.endswith("*")]
        if any(req.startswith(prefix) for req in required for prefix in prefixes):
            return user
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient role permissions")

    return dependency
