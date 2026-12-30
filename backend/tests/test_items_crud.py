def _auth_header(client, email="owner1@findback.io", role="owner"):
    res = client.post(
        "/api/auth/register",
        json={"full_name": "Test User", "email": email, "password": "password123", "role": role},
    )
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_register_and_list_items(client):
    headers = _auth_header(client)
    res = client.post(
        "/api/items",
        headers=headers,
        json={
            "name": "Black Backpack",
            "category": "bag",
            "secret_identifier": "Blue physics notebook",
            "last_known_location": "Block B",
        },
    )
    assert res.status_code == 201
    item = res.json()
    assert item["qr_token"].startswith("FB-")
    assert item["status"] == "protected"

    listed = client.get("/api/items", headers=headers)
    assert listed.status_code == 200
    assert len(listed.json()) == 1
