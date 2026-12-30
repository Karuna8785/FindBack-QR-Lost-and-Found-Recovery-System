"""Lost & Found Reports router with category & location search."""

from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.report import ReportCreate, ReportResponse
from app.services.auth_service import get_current_user
from app.services.report_service import create_report, search_reports

router = APIRouter(prefix="/api/reports", tags=["Lost & Found Reports"])


@router.post("", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
def submit_report(
    payload: ReportCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Report a lost or found item."""
    return create_report(db, reporter_id=current_user.id, reporter_role=current_user.role, payload=payload)


@router.get("", response_model=List[ReportResponse])
def search_lost_found_reports(
    category: Optional[str] = Query(default=None),
    location: Optional[str] = Query(default=None),
    report_type: Optional[str] = Query(default=None),
    status_filter: Optional[str] = Query(default=None, alias="status"),
    q: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    """Search lost and found reports by category, location, type, status, or keyword."""
    return search_reports(
        db,
        category=category,
        location=location,
        report_type=report_type,
        status=status_filter,
        query_text=q,
    )
