"""Batch QR sticker sheet generator for multiple belongings."""

from typing import Iterable, Tuple
from app.services.qr_service import generate_qr_png_base64


def generate_batch_label_sheet_html(items: Iterable[Tuple[str, str, str]]) -> str:
    """Render an HTML grid of printable QR stickers for (qr_token, name, category) tuples."""
    cards = []
    for qr_token, name, category in items:
        uri = generate_qr_png_base64(qr_token)
        cards.append(
            f'<div class="sticker"><img src="{uri}" alt="{qr_token}" />'
            f'<div><strong>{name}</strong></div>'
            f'<div>{category} • {qr_token}</div></div>'
        )
    body = "\n".join(cards)
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8" /><title>FindBack Batch QR Sheet</title>
<style>
body {{ background:#0A0A0C; color:#D4AF37; font-family:sans-serif; display:grid; grid-template-columns:repeat(3,1fr); gap:16px; padding:20px; }}
.sticker {{ border:2px solid #D4AF37; border-radius:12px; padding:12px; text-align:center; background:#141418; }}
.sticker img {{ width:140px; height:140px; background:#D4AF37; padding:6px; border-radius:8px; }}
</style></head><body>{body}</body></html>"""
