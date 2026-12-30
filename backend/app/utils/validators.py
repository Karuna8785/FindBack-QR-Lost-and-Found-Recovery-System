"""Validation helpers for QR tokens and item categories."""

import re

QR_TOKEN_REGEX = re.compile(r"^FB-[A-Z0-9]{4,8}-\d{4}$")

VALID_CATEGORIES = {
    "keys",
    "bag",
    "id_card",
    "electronics",
    "umbrella",
    "luggage",
    "wallet",
    "other",
}


def is_valid_qr_token(token: str) -> bool:
    """Return True if token matches FindBack QR token format."""
    return bool(QR_TOKEN_REGEX.match(token.strip().upper()))


def normalize_category(category: str) -> str:
    """Normalize category string or fall back to 'other'."""
    cleaned = category.strip().lower()
    return cleaned if cleaned in VALID_CATEGORIES else "other"
