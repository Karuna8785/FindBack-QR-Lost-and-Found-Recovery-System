def test_qr_endpoints_png_svg_label(client):
    reg = client.post(
        "/api/auth/register",
        json={"full_name": "QR Owner", "email": "qr@findback.io", "password": "password123", "role": "owner"},
    )
    headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}
    item = client.post(
        "/api/items",
        headers=headers,
        json={"name": "ID Card", "category": "id_card", "secret_identifier": "ID 4419"},
    ).json()
    token = item["qr_token"]

    assert client.get(f"/api/qr/{token}/png").headers["content-type"] == "image/png"
    assert "image/svg+xml" in client.get(f"/api/qr/{token}/svg").headers["content-type"]
    label = client.get(f"/api/qr/{token}/label")
    assert label.status_code == 200
    assert token in label.text
