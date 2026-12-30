"""Ownership verification & claim scoring service."""

from datetime import datetime, timezone
from difflib import SequenceMatcher
from sqlalchemy.orm import Session

from app.models.item import Item
from app.models.verification import OwnershipClaim
from app.schemas.messaging_analytics import ClaimCreate, ClaimDecision
from app.services.item_service import record_audit_event


def compute_secret_match_score(secret_identifier: str, submitted_answer: str) -> float:
    """Compute similarity percentage (0-100) between stored secret mark and claimant answer."""
    a = secret_identifier.strip().lower()
    b = submitted_answer.strip().lower()
    if not a or not b:
        return 0.0
    if a == b or a in b or b in a:
        return 98.0
    ratio = SequenceMatcher(None, a, b).ratio()
    return round(ratio * 100.0, 2)


def submit_claim(db: Session, item: Item, claimant_id: int, payload: ClaimCreate) -> OwnershipClaim:
    """Submit an ownership verification claim against an item's secret identifier."""
    score = compute_secret_match_score(item.secret_identifier, payload.submitted_answer)
    claim = OwnershipClaim(
        item_id=item.id,
        claimant_id=claimant_id,
        challenge_question=payload.challenge_question,
        submitted_answer=payload.submitted_answer,
        proof_notes=payload.proof_notes,
        match_score=score,
        status="pending",
    )
    db.add(claim)
    record_audit_event(
        db,
        item_id=item.id,
        actor_role="owner",
        event_type="CLAIM_SUBMITTED",
        previous_status=item.status,
        new_status=item.status,
        details=f"Ownership claim submitted (match score {score}%)",
    )
    db.commit()
    db.refresh(claim)
    return claim


def review_claim(
    db: Session,
    claim: OwnershipClaim,
    reviewer_id: int,
    reviewer_role: str,
    decision: ClaimDecision,
) -> OwnershipClaim:
    """Approve or reject an ownership claim and transition item status accordingly."""
    claim.status = decision.decision
    claim.reviewed_by = reviewer_id
    claim.reviewed_at = datetime.now(timezone.utc)

    item = db.query(Item).filter(Item.id == claim.item_id).first()
    if item and decision.decision == "approved":
        prev = item.status
        item.status = "verified"
        record_audit_event(
            db,
            item_id=item.id,
            actor_role=reviewer_role,
            event_type="OWNERSHIP_VERIFIED",
            previous_status=prev,
            new_status="verified",
            details=decision.notes or "Ownership verified and approved for handover",
        )
    elif item:
        record_audit_event(
            db,
            item_id=item.id,
            actor_role=reviewer_role,
            event_type="CLAIM_REJECTED",
            previous_status=item.status,
            new_status=item.status,
            details=decision.notes or "Ownership claim rejected",
        )

    db.commit()
    db.refresh(claim)
    return claim
