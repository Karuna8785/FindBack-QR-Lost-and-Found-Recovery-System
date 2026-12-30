def test_public_qr_scan_hides_owner_phone_and_email(client):
    reg = client.post(
        "/api/auth/register",
        json={
            "full_name": "Hidden Owner",
            "email": "private@findback.io",
            "password": "password123",
            "phone": "+91-9988776655",
            "role": "owner",
        },
    )
    headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}
    item = client.post(
        "/api/items",
        headers=headers,
        json={"name": "Wallet", "category": "wallet", "secret_identifier": "Metro card inside"},
    ).json()

    scan = client.get(f"/api/qr/{item['qr_token']}/scan")
    assert scan.status_code == 200
    text = scan.text
    assert "9988776655" not in text
    assert "private@findback.io" not in text
    assert scan.json()["owner_alias"].startswith("Owner-")
