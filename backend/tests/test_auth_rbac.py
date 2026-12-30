def test_duplicate_email_rejected(client):
    payload = {
        "full_name": "User One",
        "email": "dup@findback.io",
        "password": "secret123",
        "role": "owner",
    }
    assert client.post("/api/auth/register", json=payload).status_code == 201
    assert client.post("/api/auth/register", json=payload).status_code == 409


def test_me_requires_token(client):
    assert client.get("/api/auth/me").status_code == 401
