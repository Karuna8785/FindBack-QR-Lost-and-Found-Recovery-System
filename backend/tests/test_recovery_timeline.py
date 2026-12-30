def test_recovery_timeline_records_all_transitions(client):
    reg = client.post(
        "/api/auth/register",
        json={"full_name": "Timeline Owner", "email": "tl@findback.io", "password": "password123", "role": "owner"},
    )
    headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}
    item = client.post(
        "/api/items",
        headers=headers,
        json={"name": "Umbrella", "category": "umbrella", "secret_identifier": "Gold handle"},
    ).json()

    client.patch(f"/api/items/{item['id']}", headers=headers, json={"status": "lost"})
    client.get(f"/api/qr/{item['qr_token']}/scan")
    client.post(f"/api/items/{item['id']}/recover", headers=headers)

    timeline = client.get(f"/api/items/{item['id']}/timeline", headers=headers)
    assert timeline.status_code == 200
    events = [e["event_type"] for e in timeline.json()]
    assert "ITEM_REGISTERED" in events
    assert "STATUS_CHANGED" in events
    assert "QR_SCANNED" in events
    assert "ITEM_RECOVERED" in events
