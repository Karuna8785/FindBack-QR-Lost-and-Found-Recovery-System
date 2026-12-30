"""QR Code generation & printable sticker label service."""

import base64
import io
import secrets
from datetime import datetime, timezone

import qrcode
import qrcode.image.svg

from app.config import get_settings


def generate_unique_qr_token() -> str:
    """Generate a human-readable, collision-resistant FindBack QR token."""
    code = secrets.token_hex(2).upper()
    year = datetime.now(timezone.utc).year
    suffix = secrets.token_hex(2).upper()
    return f"FB-{code}{suffix[:2]}-{year}"


def build_scan_url(qr_token: str) -> str:
    """Build the public scan URL encoded into the QR code."""
    settings = get_settings()
    base = settings.qr_base_url.rstrip("/")
    return f"{base}/{qr_token}"


def generate_qr_png_bytes(qr_token: str, fill_color: str = "#0A0A0C", back_color: str = "#D4AF37") -> bytes:
    """Render a PNG QR code image for the given QR token."""
    scan_url = build_scan_url(qr_token)
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=3,
    )
    qr.add_data(scan_url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def generate_qr_png_base64(qr_token: str) -> str:
    """Return a base64-encoded PNG data URI for embedding in JSON/HTML."""
    raw = generate_qr_png_bytes(qr_token)
    encoded = base64.b64encode(raw).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def generate_qr_svg(qr_token: str) -> str:
    """Render an inline SVG QR code string for crisp vector printing."""
    scan_url = build_scan_url(qr_token)
    factory = qrcode.image.svg.SvgPathImage
    img = qrcode.make(scan_url, image_factory=factory, box_size=12, border=2)
    buf = io.BytesIO()
    img.save(buf)
    return buf.getvalue().decode("utf-8")


def generate_printable_label_html(qr_token: str, item_name: str, category: str) -> str:
    """Generate a printable Gold/Black/Silver/Orange/Green QR sticker label sheet."""
    data_uri = generate_qr_png_base64(qr_token)
    scan_url = build_scan_url(qr_token)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>FindBack Printable QR Label - {qr_token}</title>
  <style>
    body {{
      font-family: 'Segoe UI', Arial, sans-serif;
      background: #0A0A0C;
      color: #C0C5CE;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
      margin: 0;
    }}
    .label-card {{
      width: 340px;
      background: #121216;
      border: 3px solid #D4AF37;
      border-radius: 16px;
      padding: 20px;
      text-align: center;
      box-shadow: 0 12px 30px rgba(212, 175, 55, 0.25);
    }}
    .brand {{
      color: #D4AF37;
      font-weight: 800;
      font-size: 20px;
      letter-spacing: 1.5px;
      margin-bottom: 4px;
    }}
    .tagline {{
      color: #10B981;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      margin-bottom: 14px;
    }}
    .qr-wrap {{
      background: #D4AF37;
      padding: 10px;
      border-radius: 12px;
      display: inline-block;
      margin-bottom: 12px;
    }}
    .qr-wrap img {{
      width: 190px;
      height: 190px;
      display: block;
    }}
    .item-title {{
      color: #FFFFFF;
      font-size: 16px;
      font-weight: 700;
      margin: 6px 0 2px;
    }}
    .token-pill {{
      display: inline-block;
      background: #FF6B1A;
      color: #0A0A0C;
      font-weight: 800;
      font-size: 13px;
      padding: 4px 12px;
      border-radius: 999px;
      margin: 8px 0;
    }}
    .privacy-note {{
      font-size: 11px;
      color: #C0C5CE;
      border-top: 1px solid #2A2A32;
      padding-top: 10px;
      margin-top: 8px;
    }}
    @media print {{
      body {{ background: #FFFFFF; }}
      .no-print {{ display: none; }}
    }}
  </style>
</head>
<body>
  <div class="label-card">
    <div class="brand">FINDBACK</div>
    <div class="tagline">Privacy-Protected QR Recovery</div>
    <div class="qr-wrap">
      <img src="{data_uri}" alt="QR Code {qr_token}" />
    </div>
    <div class="item-title">{item_name} ({category})</div>
    <div class="token-pill">{qr_token}</div>
    <div class="privacy-note">
      Found this item? Scan the QR code or visit<br />
      <strong>{scan_url}</strong><br />
      Message the owner anonymously — no phone number exposed.
    </div>
  </div>
</body>
</html>"""
