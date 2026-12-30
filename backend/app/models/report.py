"""Lost and Found Report ORM model."""

from datetime import date, datetime, timezone
from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class LostFoundReport(Base):
    """Public lost or found item report searchable by category and location."""

    __tablename__ = "lost_found_reports"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("items.id", ondelete="SET NULL"), nullable=True, index=True)
    reporter_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    report_type = Column(String(16), nullable=False, index=True)  # lost | found
    title = Column(String(160), nullable=False)
    category = Column(String(40), nullable=False, default="other", index=True)
    location = Column(String(180), nullable=False, index=True)
    zone = Column(String(100), nullable=True)
    incident_date = Column(Date, nullable=False, default=date.today)
    description = Column(Text, nullable=True)
    reward_note = Column(String(120), nullable=True)
    status = Column(String(24), nullable=False, default="open", index=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    item = relationship("Item", back_populates="reports")
    reporter = relationship("User", back_populates="reports")
