"""QR Code & Printable Label router + public privacy-protected QR scan endpoint."""

from fastapi import APIRouter, Depends, HTTPException, Response, status
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.item import Item
from app.schemas.item import QRScanPublicItem
from app.services.item_service import record_audit_event
from app.services.privacy_service import generate_anonymous_alias
from app.services.qr_service import (
    generate_printable_label_html,
    generate_qr_png_bytes,
    generate_qr_svg,
)

router = APIRouter(prefix="/api/qr", tags=["QR Codes & Labels"])


@router.get("/{qr_token}/scan", response_model=QRScanPublicItem)
def scan_qr_code(qr_token: str, db: Session = Depends(get_db)):
    """Public endpoint triggered when a finder scans a QR tag. Never exposes owner phone/email."""
    item = db.query(Item).filter(Item.qr_token == qr_token).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QR tag not found")

    item.qr_scan_count += 1
    record_audit_event(
        db,
        item_id=item.id,
        actor_role="finder",
        event_type="QR_SCANNED",
        previous_status=item.status,
        new_status=item.status,
        details=f"QR tag scanned (total scans: {item.qr_scan_count})",
    )
    db.commit()

    return QRScanPublicItem(
        qr_token=item.qr_token,
        item_id=item.id,
        name=item.name,
        category=item.category,
        brand_or_model=item.brand_or_model,
        color=item.color,
        description=item.description,
        status=item.status,
        owner_alias=generate_anonymous_alias("owner", str(item.owner_id)),
    )


@router.get("/{qr_token}/png")
def download_qr_png(qr_token: str, db: Session = Depends(get_db)):
    """Download a Gold & Black PNG QR code for the registered item."""
    item = db.query(Item).filter(Item.qr_token == qr_token).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QR tag not found")
    png_bytes = generate_qr_png_bytes(qr_token)
    return Response(
        content=png_bytes,
        media_type="image/png",
        headers={"Content-Disposition": f'attachment; filename="{qr_token}.png"'},
    )


@router.get("/{qr_token}/svg")
def download_qr_svg(qr_token: str, db: Session = Depends(get_db)):
    """Download a crisp vector SVG QR code."""
    item = db.query(Item).filter(Item.qr_token == qr_token).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QR tag not found")
    svg_str = generate_qr_svg(qr_token)
    return Response(
        content=svg_str,
        media_type="image/svg+xml",
        headers={"Content-Disposition": f'attachment; filename="{qr_token}.svg"'},
    )


@router.get("/{qr_token}/label", response_class=HTMLResponse)
def get_printable_qr_label(qr_token: str, db: Session = Depends(get_db)):
    """Return a ready-to-print HTML QR sticker label."""
    item = db.query(Item).filter(Item.qr_token == qr_token).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QR tag not found")
    html = generate_printable_label_html(qr_token, item.name, item.category)
    return HTMLResponse(content=html)
