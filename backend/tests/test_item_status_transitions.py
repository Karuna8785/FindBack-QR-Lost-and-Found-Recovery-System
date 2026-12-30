def test_update_item_and_mark_recovered(client):
    reg = client.post(
        "/api/auth/register",
        json={"full_name": "Owner Two", "email": "o2@findback.io", "password": "password123", "role": "owner"},
    )
    headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}
    item = client.post(
        "/api/items",
        headers=headers,
        json={"name": "Car Keys", "category": "keys", "secret_identifier": "1998 brass tag"},
    ).json()

    patched = client.patch(f"/api/items/{item['id']}", headers=headers, json={"status": "lost"})
    assert patched.status_code == 200
    assert patched.json()["status"] == "lost"

    recovered = client.post(f"/api/items/{item['id']}/recover", headers=headers)
    assert recovered.status_code == 200
    assert recovered.json()["status"] == "recovered"
