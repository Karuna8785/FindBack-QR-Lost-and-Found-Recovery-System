"""Item registration, status transition, and QR lookup service."""

from sqlalchemy.orm import Session

from app.models.audit_log import RecoveryAuditLog
from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate
from app.services.qr_service import generate_unique_qr_token


def record_audit_event(
    db: Session,
    item_id: int,
    actor_role: str,
    event_type: str,
    previous_status: str | None = None,
    new_status: str | None = None,
    details: str | None = None,
) -> RecoveryAuditLog:
    """Append an immutable recovery status tracking log entry."""
    log = RecoveryAuditLog(
        item_id=item_id,
        actor_role=actor_role,
        event_type=event_type,
        previous_status=previous_status,
        new_status=new_status,
        details=details,
    )
    db.add(log)
    return log


def create_item(db: Session, owner_id: int, payload: ItemCreate) -> Item:
    """Register a new personal belonging and assign a unique QR token."""
    token = generate_unique_qr_token()
    while db.query(Item).filter(Item.qr_token == token).first():
        token = generate_unique_qr_token()

    item = Item(
        owner_id=owner_id,
        qr_token=token,
        name=payload.name,
        category=payload.category,
        brand_or_model=payload.brand_or_model,
        color=payload.color,
        description=payload.description,
        secret_identifier=payload.secret_identifier,
        last_known_location=payload.last_known_location,
        status="protected",
    )
    db.add(item)
    db.flush()
    record_audit_event(
        db,
        item_id=item.id,
        actor_role="owner",
        event_type="ITEM_REGISTERED",
        previous_status=None,
        new_status="protected",
        details=f"Registered '{item.name}' with QR {token}",
    )
    db.commit()
    db.refresh(item)
    return item


def update_item(db: Session, item: Item, payload: ItemUpdate, actor_role: str = "owner") -> Item:
    """Update item details or recovery status with audit trail."""
    prev_status = item.status
    data = payload.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(item, key, value)

    if "status" in data and data["status"] != prev_status:
        record_audit_event(
            db,
            item_id=item.id,
            actor_role=actor_role,
            event_type="STATUS_CHANGED",
            previous_status=prev_status,
            new_status=item.status,
            details=f"Status updated from {prev_status} to {item.status}",
        )

    db.commit()
    db.refresh(item)
    return item
