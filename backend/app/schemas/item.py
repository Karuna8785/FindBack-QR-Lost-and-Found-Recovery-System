"""Belonging / Item and QR scan Pydantic schemas."""

from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field

ItemCategory = Literal["keys", "bag", "id_card", "electronics", "umbrella", "luggage", "wallet", "other"]
ItemStatus = Literal["protected", "lost", "found", "verified", "recovered"]


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=140)
    category: ItemCategory = "other"
    brand_or_model: Optional[str] = Field(default=None, max_length=120)
    color: Optional[str] = Field(default=None, max_length=60)
    description: Optional[str] = Field(default=None, max_length=1000)
    secret_identifier: str = Field(..., min_length=3, max_length=255)
    last_known_location: Optional[str] = Field(default=None, max_length=180)


class ItemUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=140)
    category: Optional[ItemCategory] = None
    brand_or_model: Optional[str] = Field(default=None, max_length=120)
    color: Optional[str] = Field(default=None, max_length=60)
    description: Optional[str] = Field(default=None, max_length=1000)
    last_known_location: Optional[str] = Field(default=None, max_length=180)
    status: Optional[ItemStatus] = None


class ItemResponse(BaseModel):
    id: int
    owner_id: int
    qr_token: str
    name: str
    category: str
    brand_or_model: Optional[str] = None
    color: Optional[str] = None
    description: Optional[str] = None
    last_known_location: Optional[str] = None
    status: str
    qr_scan_count: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class QRScanPublicItem(BaseModel):
    """Privacy-safe item card shown to a finder upon scanning a QR tag (no phone/email)."""

    qr_token: str
    item_id: int
    name: str
    category: str
    brand_or_model: Optional[str] = None
    color: Optional[str] = None
    description: Optional[str] = None
    status: str
    owner_alias: str
    privacy_notice: str = "Owner contact details are hidden. Use anonymous relay chat below."
