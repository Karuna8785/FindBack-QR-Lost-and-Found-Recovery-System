"""Item ORM model representing registered personal belongings with QR tags."""

from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class Item(Base):
    """Personal belonging protected by a unique FindBack QR token."""

    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    qr_token = Column(String(64), unique=True, nullable=False, index=True)
    name = Column(String(140), nullable=False)
    category = Column(String(40), nullable=False, default="other", index=True)
    brand_or_model = Column(String(120), nullable=True)
    color = Column(String(60), nullable=True)
    description = Column(Text, nullable=True)
    secret_identifier = Column(String(255), nullable=False)
    last_known_location = Column(String(180), nullable=True)
    status = Column(String(24), nullable=False, default="protected", index=True)
    qr_scan_count = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    owner = relationship("User", back_populates="items")
    reports = relationship("LostFoundReport", back_populates="item")
    messages = relationship("AnonymousMessage", back_populates="item", cascade="all, delete-orphan")
    claims = relationship("OwnershipClaim", back_populates="item", cascade="all, delete-orphan")
    audit_logs = relationship("RecoveryAuditLog", back_populates="item", cascade="all, delete-orphan")
