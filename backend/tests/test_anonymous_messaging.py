def test_anonymous_relay_messaging_and_redaction(client):
    reg = client.post(
        "/api/auth/register",
        json={"full_name": "Bag Owner", "email": "bag@findback.io", "password": "password123", "role": "owner"},
    )
    headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}
    item = client.post(
        "/api/items",
        headers=headers,
        json={"name": "Student Bag", "category": "bag", "secret_identifier": "Sticker inside"},
    ).json()

    msg = client.post(
        "/api/messages",
        json={
            "qr_token": item["qr_token"],
            "sender_role": "finder",
            "message_text": "Found your bag! My number is 9123456789.",
            "location_hint": "Main Gate Security",
        },
    )
    assert msg.status_code == 201
    data = msg.json()
    assert data["is_redacted"] is True
    assert "9123456789" not in data["message_text"]

    thread = client.get(f"/api/messages/{item['qr_token']}")
    assert thread.status_code == 200
    assert len(thread.json()) == 1
