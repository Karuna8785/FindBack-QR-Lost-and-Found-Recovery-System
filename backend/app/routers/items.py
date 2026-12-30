"""Belongings / Items router: register items, list my items, update status, audit trail."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.audit_log import RecoveryAuditLog
from app.models.item import Item
from app.models.user import User
from app.schemas.item import ItemCreate, ItemResponse, ItemUpdate
from app.schemas.messaging_analytics import AuditLogResponse
from app.services.auth_service import get_current_user
from app.services.item_service import create_item, record_audit_event, update_item

router = APIRouter(prefix="/api/items", tags=["Belongings"])


@router.post("", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def register_item(
    payload: ItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Register a personal belonging and generate its unique QR token."""
    return create_item(db, owner_id=current_user.id, payload=payload)


@router.get("", response_model=List[ItemResponse])
def list_my_items(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List belongings owned by the authenticated user (or all items for admin)."""
    q = db.query(Item)
    if current_user.role != "admin":
        q = q.filter(Item.owner_id == current_user.id)
    return q.order_by(Item.created_at.desc()).all()


@router.get("/{item_id}", response_model=ItemResponse)
def get_item_detail(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get details of a registered belonging."""
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    if item.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to view this item")
    return item


@router.patch("/{item_id}", response_model=ItemResponse)
def patch_item(
    item_id: int,
    payload: ItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update item metadata or recovery status."""
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    if item.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this item")
    return update_item(db, item=item, payload=payload, actor_role=current_user.role)


@router.post("/{item_id}/recover", response_model=ItemResponse)
def mark_item_recovered(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Mark an item as recovered after safe handover."""
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    if item.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")

    prev = item.status
    item.status = "recovered"
    record_audit_event(
        db,
        item_id=item.id,
        actor_role=current_user.role,
        event_type="ITEM_RECOVERED",
        previous_status=prev,
        new_status="recovered",
        details="Item safely returned to owner",
    )
    db.commit()
    db.refresh(item)
    return item


@router.get("/{item_id}/timeline", response_model=List[AuditLogResponse])
def get_item_recovery_timeline(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Fetch recovery status tracking timeline for an item."""
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    if item.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")
    return (
        db.query(RecoveryAuditLog)
        .filter(RecoveryAuditLog.item_id == item_id)
        .order_by(RecoveryAuditLog.created_at.asc())
        .all()
    )
