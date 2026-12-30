"""Privacy protection service: masks phone numbers, redacts PII, generates anonymous aliases."""

import hashlib
import re
from typing import Tuple

from app.config import get_settings

PHONE_PATTERN = re.compile(r"(\+?\d[\d\s\-().]{6,}\d)")
EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")


def mask_phone(phone: str | None) -> str | None:
    """Mask all digits except the last 4 to protect owner phone numbers."""
    if not phone:
        return None
    digits = re.sub(r"\D", "", phone)
    if len(digits) < 4:
        return "XXXX"
    return f"XXXXXX{digits[-4:]}"


def generate_anonymous_alias(role: str, seed_value: str) -> str:
    """Generate a deterministic, non-identifying relay alias such as Owner-4A9C."""
    settings = get_settings()
    digest = hashlib.sha256(f"{settings.privacy_salt}:{role}:{seed_value}".encode()).hexdigest()[:4].upper()
    prefix = role.capitalize() if role in {"owner", "finder", "admin"} else "User"
    return f"{prefix}-{digest}"


def sanitize_relay_message(text: str) -> Tuple[str, bool]:
    """Redact accidental phone numbers or email addresses from anonymous relay messages."""
    redacted = False
    cleaned = text

    if PHONE_PATTERN.search(cleaned):
        cleaned = PHONE_PATTERN.sub("[PHONE REDACTED]", cleaned)
        redacted = True

    if EMAIL_PATTERN.search(cleaned):
        cleaned = EMAIL_PATTERN.sub("[EMAIL REDACTED]", cleaned)
        redacted = True

    return cleaned, redacted
