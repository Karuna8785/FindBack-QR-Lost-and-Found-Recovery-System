"""Anonymous messaging, ownership verification, and analytics Pydantic schemas."""

from datetime import datetime
from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class AnonymousMessageCreate(BaseModel):
    qr_token: str
    report_id: Optional[int] = None
    sender_role: Literal["owner", "finder", "admin"] = "finder"
    message_text: str = Field(..., min_length=2, max_length=1500)
    location_hint: Optional[str] = Field(default=None, max_length=180)


class AnonymousMessageResponse(BaseModel):
    id: int
    item_id: int
    report_id: Optional[int] = None
    sender_role: str
    sender_alias: str
    recipient_alias: str
    message_text: str
    location_hint: Optional[str] = None
    is_redacted: bool
    is_read: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class ClaimCreate(BaseModel):
    qr_token: str
    challenge_question: str = Field(default="Describe a unique mark or contents inside this item", max_length=255)
    submitted_answer: str = Field(..., min_length=2, max_length=255)
    proof_notes: Optional[str] = Field(default=None, max_length=1000)


class ClaimDecision(BaseModel):
    decision: Literal["approved", "rejected"]
    notes: Optional[str] = Field(default=None, max_length=500)


class ClaimResponse(BaseModel):
    id: int
    item_id: int
    claimant_id: int
    challenge_question: str
    submitted_answer: str
    proof_notes: Optional[str] = None
    match_score: float
    status: str
    reviewed_by: Optional[int] = None
    reviewed_at: Optional[datetime] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class AuditLogResponse(BaseModel):
    id: int
    item_id: int
    actor_role: str
    event_type: str
    previous_status: Optional[str] = None
    new_status: Optional[str] = None
    details: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class AnalyticsSummary(BaseModel):
    total_items: int
    lost_items: int
    found_items: int
    recovered_items: int
    recovery_rate_percent: float
    total_reports: int
    total_anonymous_messages: int
    total_qr_scans: int
    by_category: Dict[str, int]
    by_status: Dict[str, int]
    top_locations: List[Dict[str, object]]
