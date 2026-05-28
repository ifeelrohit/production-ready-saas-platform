from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field, field_validator


class UserRole(str, Enum):
    super_admin = "Super Admin"
    business_owner = "Business Owner"
    sales_manager = "Sales Manager"
    sales_executive = "Sales Executive"
    accountant = "Accountant"


class OTPRequest(BaseModel):
    mobile: str = Field(..., examples=["9876543210"])

    @field_validator("mobile")
    @classmethod
    def validate_mobile(cls, value: str) -> str:
        digits = "".join(ch for ch in value if ch.isdigit())
        if len(digits) != 10:
            raise ValueError("Enter a valid 10 digit Indian mobile number")
        return digits


class OTPVerify(BaseModel):
    mobile: str
    otp: str = Field(..., min_length=4, max_length=8)


class CustomerCreate(BaseModel):
    name: str
    mobile: str
    city: str
    state: str
    gstin: str | None = None
    category: str = "Retail"
    tags: list[str] = []


class InvoiceItem(BaseModel):
    description: str
    hsn_sac: str
    quantity: float = 1
    rate: float
    gst_rate: float = Field(18, ge=0, le=28)


class InvoiceCreate(BaseModel):
    customer_id: str
    place_of_supply: str
    items: list[InvoiceItem]
    due_date: datetime | None = None
    notes: str | None = None


class CampaignCreate(BaseModel):
    name: str
    template_name: str
    segment: str
    scheduled_for: datetime | None = None


class WhatsAppMessageCreate(BaseModel):
    customer_id: str
    direction: str = "outbound"
    body: str
    template_name: str | None = None
