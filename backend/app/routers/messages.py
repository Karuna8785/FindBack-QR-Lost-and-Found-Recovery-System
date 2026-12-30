"""Anonymous owner-finder communication relay router."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.item import Item
from app.schemas.messaging_analytics import AnonymousMessageCreate, AnonymousMessageResponse
from app.services.messaging_service import list_item_messages, send_anonymous_message

router = APIRouter(prefix="/api/messages", tags=["Anonymous Relay"])


@router.post("", response_model=AnonymousMessageResponse, status_code=status.HTTP_201_CREATED)
def post_anonymous_message(payload: AnonymousMessageCreate, db: Session = Depends(get_db)):
    """Send an anonymous message via QR token without exposing phone numbers or emails."""
    item = db.query(Item).filter(Item.qr_token == payload.qr_token).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QR token not found")
    return send_anonymous_message(db, item=item, payload=payload)


@router.get("/{qr_token}", response_model=List[AnonymousMessageResponse])
def get_anonymous_thread(qr_token: str, db: Session = Depends(get_db)):
    """Retrieve the privacy-protected anonymous message thread for a QR token."""
    item = db.query(Item).filter(Item.qr_token == qr_token).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QR token not found")
    return list_item_messages(db, item_id=item.id)
