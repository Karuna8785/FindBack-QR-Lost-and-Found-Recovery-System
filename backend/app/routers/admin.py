"""Admin moderation and user/item oversight router."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.item import Item
from app.models.user import User
from app.schemas.auth import UserPublic
from app.schemas.item import ItemResponse
from app.services.auth_service import require_roles

router = APIRouter(prefix="/api/admin", tags=["Admin"])


@router.get("/users", response_model=List[UserPublic])
def list_all_users(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles("admin")),
):
    """Admin-only list of all platform users (phones remain masked)."""
    return db.query(User).order_by(User.created_at.desc()).all()


@router.get("/items", response_model=List[ItemResponse])
def list_all_items_admin(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles("admin")),
):
    """Admin-only list of all registered QR belongings."""
    return db.query(Item).order_by(Item.created_at.desc()).all()


@router.patch("/users/{user_id}/toggle", response_model=UserPublic)
def toggle_user_active(
    user_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles("admin")),
):
    """Activate or suspend a user account."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    user.is_active = not user.is_active
    db.commit()
    db.refresh(user)
    return user
