"""Lost-item analytics router."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.messaging_analytics import AnalyticsSummary
from app.services.analytics_service import build_analytics_summary

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])


@router.get("/summary", response_model=AnalyticsSummary)
def get_analytics_summary(db: Session = Depends(get_db)):
    """Return aggregated lost-item, recovery rate, category, and location hotspot metrics."""
    return build_analytics_summary(db)
