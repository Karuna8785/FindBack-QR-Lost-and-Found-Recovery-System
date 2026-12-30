"""Lost & Found Report Pydantic schemas."""

from datetime import date, datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field

from app.schemas.item import ItemCategory

ReportType = Literal["lost", "found"]
ReportStatus = Literal["open", "matched", "verified", "resolved", "closed"]


class ReportCreate(BaseModel):
    item_id: Optional[int] = None
    report_type: ReportType
    title: str = Field(..., min_length=3, max_length=160)
    category: ItemCategory = "other"
    location: str = Field(..., min_length=2, max_length=180)
    zone: Optional[str] = Field(default=None, max_length=100)
    incident_date: Optional[date] = None
    description: Optional[str] = Field(default=None, max_length=1500)
    reward_note: Optional[str] = Field(default=None, max_length=120)


class ReportResponse(BaseModel):
    id: int
    item_id: Optional[int] = None
    reporter_id: int
    report_type: str
    title: str
    category: str
    location: str
    zone: Optional[str] = None
    incident_date: date
    description: Optional[str] = None
    reward_note: Optional[str] = None
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
