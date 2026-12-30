def test_register_and_login_owner(client):
    reg = client.post(
        "/api/auth/register",
        json={
            "full_name": "Aarav Sharma",
            "email": "aarav@findback.io",
            "password": "password123",
            "phone": "+91-9876543210",
            "role": "owner",
        },
    )
    assert reg.status_code == 201
    data = reg.json()
    assert data["user"]["phone_masked"] == "XXXXXX3210"
    assert "access_token" in data

    login = client.post(
        "/api/auth/login",
        json={"email": "aarav@findback.io", "password": "password123"},
    )
    assert login.status_code == 200
    assert login.json()["user"]["role"] == "owner"
