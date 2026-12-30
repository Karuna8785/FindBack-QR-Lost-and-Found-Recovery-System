"""Ownership Verification Claim ORM model."""

from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class OwnershipClaim(Base):
    """Challenge-response claim to verify true ownership before handover."""

    __tablename__ = "ownership_claims"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("items.id", ondelete="CASCADE"), nullable=False, index=True)
    claimant_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    challenge_question = Column(String(255), nullable=False)
    submitted_answer = Column(String(255), nullable=False)
    proof_notes = Column(Text, nullable=True)
    match_score = Column(Float, nullable=False, default=0.0)
    status = Column(String(24), nullable=False, default="pending", index=True)  # pending | approved | rejected
    reviewed_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    reviewed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    item = relationship("Item", back_populates="claims")
