from app.services.qr_service import generate_printable_label_html, generate_qr_png_bytes, generate_qr_svg


def test_qr_png_and_svg_generation():
    png = generate_qr_png_bytes("FB-1234-2026")
    assert png.startswith(b"\x89PNG")
    svg = generate_qr_svg("FB-1234-2026")
    assert "<svg" in svg


def test_printable_label_html_contains_theme_and_token():
    html = generate_printable_label_html("FB-9999-2026", "Silver Umbrella", "umbrella")
    assert "FB-9999-2026" in html
    assert "#D4AF37" in html
    assert "Silver Umbrella" in html
