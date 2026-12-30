"""Lost & Found reporting and category/location search service."""

from datetime import date
from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.item import Item
from app.models.report import LostFoundReport
from app.schemas.report import ReportCreate
from app.services.item_service import record_audit_event


def create_report(db: Session, reporter_id: int, reporter_role: str, payload: ReportCreate) -> LostFoundReport:
    """Create a lost or found report and synchronize linked item status if applicable."""
    report = LostFoundReport(
        item_id=payload.item_id,
        reporter_id=reporter_id,
        report_type=payload.report_type,
        title=payload.title,
        category=payload.category,
        location=payload.location,
        zone=payload.zone,
        incident_date=payload.incident_date or date.today(),
        description=payload.description,
        reward_note=payload.reward_note,
        status="open",
    )
    db.add(report)

    if payload.item_id:
        item = db.query(Item).filter(Item.id == payload.item_id).first()
        if item:
            prev = item.status
            item.status = payload.report_type
            record_audit_event(
                db,
                item_id=item.id,
                actor_role=reporter_role,
                event_type=f"REPORT_{payload.report_type.upper()}",
                previous_status=prev,
                new_status=item.status,
                details=f"Reported {payload.report_type} at {payload.location}",
            )

    db.commit()
    db.refresh(report)
    return report


def search_reports(
    db: Session,
    category: Optional[str] = None,
    location: Optional[str] = None,
    report_type: Optional[str] = None,
    status: Optional[str] = None,
    query_text: Optional[str] = None,
) -> List[LostFoundReport]:
    """Search lost & found reports by category, location, type, status, and keyword."""
    q = db.query(LostFoundReport)
    if category:
        q = q.filter(LostFoundReport.category == category)
    if report_type:
        q = q.filter(LostFoundReport.report_type == report_type)
    if status:
        q = q.filter(LostFoundReport.status == status)
    if location:
        q = q.filter(LostFoundReport.location.ilike(f"%{location}%"))
    if query_text:
        like_term = f"%{query_text}%"
        q = q.filter(
            (LostFoundReport.title.ilike(like_term))
            | (LostFoundReport.description.ilike(like_term))
        )
    return q.order_by(LostFoundReport.created_at.desc()).all()
