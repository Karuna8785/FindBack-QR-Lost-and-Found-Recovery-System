"""Ownership verification router."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.item import Item
from app.models.user import User
from app.models.verification import OwnershipClaim
from app.schemas.messaging_analytics import ClaimCreate, ClaimDecision, ClaimResponse
from app.services.auth_service import get_current_user, require_roles
from app.services.verification_service import review_claim, submit_claim

router = APIRouter(prefix="/api/verification", tags=["Ownership Verification"])


@router.post("/claims", response_model=ClaimResponse, status_code=status.HTTP_201_CREATED)
def create_ownership_claim(
    payload: ClaimCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Submit an ownership verification claim for a lost/found item."""
    item = db.query(Item).filter(Item.qr_token == payload.qr_token).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item QR token not found")
    return submit_claim(db, item=item, claimant_id=current_user.id, payload=payload)


@router.get("/claims", response_model=List[ClaimResponse])
def list_claims(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List ownership claims (all for admin/finder review, or user's own)."""
    q = db.query(OwnershipClaim)
    if current_user.role == "owner":
        q = q.filter(OwnershipClaim.claimant_id == current_user.id)
    return q.order_by(OwnershipClaim.created_at.desc()).all()


@router.post("/claims/{claim_id}/review", response_model=ClaimResponse)
def decide_claim(
    claim_id: int,
    decision: ClaimDecision,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "finder", "owner")),
):
    """Approve or reject an ownership verification claim."""
    claim = db.query(OwnershipClaim).filter(OwnershipClaim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Claim not found")
    return review_claim(
        db,
        claim=claim,
        reviewer_id=current_user.id,
        reviewer_role=current_user.role,
        decision=decision,
    )
