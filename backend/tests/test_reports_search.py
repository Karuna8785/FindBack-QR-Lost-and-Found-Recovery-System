def test_create_and_search_reports_by_category_and_location(client):
    reg = client.post(
        "/api/auth/register",
        json={"full_name": "Reporter", "email": "rep@findback.io", "password": "password123", "role": "finder"},
    )
    headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}

    r1 = client.post(
        "/api/reports",
        headers=headers,
        json={
            "report_type": "found",
            "title": "Found Silver Keys",
            "category": "keys",
            "location": "Central Library",
            "zone": "Main Quad",
        },
    )
    assert r1.status_code == 201

    res = client.get("/api/reports?category=keys&location=Library")
    assert res.status_code == 200
    assert len(res.json()) == 1
    assert res.json()[0]["title"] == "Found Silver Keys"
