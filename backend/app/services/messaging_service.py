"""Anonymous owner-finder communication relay service."""

from typing import List
from sqlalchemy.orm import Session

from app.models.item import Item
from app.models.message import AnonymousMessage
from app.schemas.messaging_analytics import AnonymousMessageCreate
from app.services.item_service import record_audit_event
from app.services.privacy_service import generate_anonymous_alias, sanitize_relay_message


def send_anonymous_message(db: Session, item: Item, payload: AnonymousMessageCreate) -> AnonymousMessage:
    """Relay an anonymous message between finder and owner with PII redaction."""
    cleaned_text, was_redacted = sanitize_relay_message(payload.message_text)

    if payload.sender_role == "finder":
        sender_alias = generate_anonymous_alias("finder", f"item-{item.id}")
        recipient_alias = generate_anonymous_alias("owner", str(item.owner_id))
    elif payload.sender_role == "owner":
        sender_alias = generate_anonymous_alias("owner", str(item.owner_id))
        recipient_alias = generate_anonymous_alias("finder", f"item-{item.id}")
    else:
        sender_alias = "Admin-HQ"
        recipient_alias = generate_anonymous_alias("owner", str(item.owner_id))

    msg = AnonymousMessage(
        item_id=item.id,
        report_id=payload.report_id,
        sender_role=payload.sender_role,
        sender_alias=sender_alias,
        recipient_alias=recipient_alias,
        message_text=cleaned_text,
        location_hint=payload.location_hint,
        is_redacted=was_redacted,
    )
    db.add(msg)

    if payload.sender_role == "finder" and item.status in {"protected", "lost"}:
        prev = item.status
        item.status = "found"
        record_audit_event(
            db,
            item_id=item.id,
            actor_role="finder",
            event_type="FINDER_CONTACTED_OWNER",
            previous_status=prev,
            new_status="found",
            details="Finder initiated anonymous QR recovery chat",
        )

    db.commit()
    db.refresh(msg)
    return msg


def list_item_messages(db: Session, item_id: int) -> List[AnonymousMessage]:
    """Return chronological anonymous relay thread for an item."""
    return (
        db.query(AnonymousMessage)
        .filter(AnonymousMessage.item_id == item_id)
        .order_by(AnonymousMessage.created_at.asc())
        .all()
    )
