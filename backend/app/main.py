from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware
from slowapi.extension import _rate_limit_exceeded_handler

from app.api import analytics, auth, billing, campaigns, crm, gst, notifications, pincode, subscriptions, uploads, whatsapp
from app.core.config import get_settings
from app.db.indexes import ensure_indexes
from app.db.mongo import ping_db

settings = get_settings()
limiter = Limiter(key_func=get_remote_address, default_limits=["200/minute"])

app = FastAPI(title=settings.app_name, version="1.0.0", docs_url="/api/docs")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
@limiter.limit("30/minute")
async def health(request: Request):
    await ping_db()
    return {"status": "ok", "service": settings.app_name}


@app.on_event("startup")
async def startup():
    await ensure_indexes()


for router in [
    auth.router,
    crm.router,
    whatsapp.router,
    gst.router,
    billing.router,
    analytics.router,
    campaigns.router,
    notifications.router,
    subscriptions.router,
    uploads.router,
    pincode.router,
]:
    app.include_router(router, prefix=settings.api_prefix)
