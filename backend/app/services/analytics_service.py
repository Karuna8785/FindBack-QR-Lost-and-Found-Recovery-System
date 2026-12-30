"""Lost-item analytics and recovery metrics service."""

from collections import Counter
from sqlalchemy.orm import Session

from app.models.item import Item
from app.models.message import AnonymousMessage
from app.models.report import LostFoundReport
from app.schemas.messaging_analytics import AnalyticsSummary


def build_analytics_summary(db: Session) -> AnalyticsSummary:
    """Aggregate lost-item, recovery-rate, category, status, and hotspot analytics."""
    items = db.query(Item).all()
    reports = db.query(LostFoundReport).all()
    total_messages = db.query(AnonymousMessage).count()

    total_items = len(items)
    lost_items = sum(1 for i in items if i.status == "lost")
    found_items = sum(1 for i in items if i.status in {"found", "verified"})
    recovered_items = sum(1 for i in items if i.status == "recovered")
    total_qr_scans = sum(i.qr_scan_count for i in items)

    ever_lost_or_recovered = lost_items + found_items + recovered_items
    recovery_rate = (
        round((recovered_items / ever_lost_or_recovered) * 100.0, 2)
        if ever_lost_or_recovered > 0
        else 0.0
    )

    by_category = dict(Counter(i.category for i in items))
    by_status = dict(Counter(i.status for i in items))

    location_counter = Counter(r.location for r in reports if r.location)
    top_locations = [
        {"location": loc, "count": cnt}
        for loc, cnt in location_counter.most_common(6)
    ]

    return AnalyticsSummary(
        total_items=total_items,
        lost_items=lost_items,
        found_items=found_items,
        recovered_items=recovered_items,
        recovery_rate_percent=recovery_rate,
        total_reports=len(reports),
        total_anonymous_messages=total_messages,
        total_qr_scans=total_qr_scans,
        by_category=by_category,
        by_status=by_status,
        top_locations=top_locations,
    )
