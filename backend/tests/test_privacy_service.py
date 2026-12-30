from app.services.privacy_service import generate_anonymous_alias, mask_phone, sanitize_relay_message


def test_mask_phone_hides_digits():
    assert mask_phone("+91-9876544821") == "XXXXXX4821"
    assert mask_phone("12") == "XXXX"
    assert mask_phone(None) is None


def test_sanitize_relay_message_redacts_pii():
    cleaned, redacted = sanitize_relay_message("Call me at 9876543210 or email test@example.com")
    assert redacted is True
    assert "9876543210" not in cleaned
    assert "test@example.com" not in cleaned
    assert "[PHONE REDACTED]" in cleaned
    assert "[EMAIL REDACTED]" in cleaned


def test_anonymous_alias_deterministic():
    a1 = generate_anonymous_alias("owner", "42")
    a2 = generate_anonymous_alias("owner", "42")
    assert a1 == a2
    assert a1.startswith("Owner-")
