"""Anonymous owner-finder communication relay ORM model."""

from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class AnonymousMessage(Base):
    """Privacy-protected relay message between finder and owner."""

    __tablename__ = "anonymous_messages"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("items.id", ondelete="CASCADE"), nullable=False, index=True)
    report_id = Column(Integer, ForeignKey("lost_found_reports.id", ondelete="SET NULL"), nullable=True)
    sender_role = Column(String(20), nullable=False)  # owner | finder | admin
    sender_alias = Column(String(64), nullable=False)
    recipient_alias = Column(String(64), nullable=False)
    message_text = Column(Text, nullable=False)
    location_hint = Column(String(180), nullable=True)
    is_redacted = Column(Boolean, nullable=False, default=False)
    is_read = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    item = relationship("Item", back_populates="messages")
