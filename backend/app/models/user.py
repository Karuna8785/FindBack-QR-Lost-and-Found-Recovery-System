"""User ORM model supporting Item Owner, Finder, and Admin roles."""

from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    """Registered platform user with privacy-masked contact fields."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(180), unique=True, nullable=False, index=True)
    phone_encrypted = Column(String(255), nullable=True)
    phone_masked = Column(String(32), nullable=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="owner", index=True)
    campus_or_city = Column(String(120), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    items = relationship("Item", back_populates="owner", cascade="all, delete-orphan")
    reports = relationship("LostFoundReport", back_populates="reporter", cascade="all, delete-orphan")
