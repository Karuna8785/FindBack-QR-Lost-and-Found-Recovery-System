def test_analytics_summary_aggregates_metrics(client):
    reg = client.post(
        "/api/auth/register",
        json={"full_name": "Analytics Owner", "email": "an@findback.io", "password": "password123", "role": "owner"},
    )
    headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}
    item = client.post(
        "/api/items",
        headers=headers,
        json={"name": "Laptop", "category": "electronics", "secret_identifier": "Serial 991"},
    ).json()
    client.post(f"/api/items/{item['id']}/recover", headers=headers)

    res = client.get("/api/analytics/summary")
    assert res.status_code == 200
    body = res.json()
    assert body["total_items"] == 1
    assert body["recovered_items"] == 1
    assert body["recovery_rate_percent"] == 100.0
