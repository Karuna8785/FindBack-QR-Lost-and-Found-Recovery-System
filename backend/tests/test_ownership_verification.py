def test_ownership_verification_claim_and_approval(client):
    owner_reg = client.post(
        "/api/auth/register",
        json={"full_name": "Owner", "email": "own@findback.io", "password": "password123", "role": "owner"},
    )
    owner_headers = {"Authorization": f"Bearer {owner_reg.json()['access_token']}"}

    admin_reg = client.post(
        "/api/auth/register",
        json={"full_name": "Admin", "email": "adm@findback.io", "password": "password123", "role": "admin"},
    )
    admin_headers = {"Authorization": f"Bearer {admin_reg.json()['access_token']}"}

    item = client.post(
        "/api/items",
        headers=owner_headers,
        json={"name": "Luggage", "category": "luggage", "secret_identifier": "Red ribbon inside zip"},
    ).json()

    claim = client.post(
        "/api/verification/claims",
        headers=owner_headers,
        json={
            "qr_token": item["qr_token"],
            "submitted_answer": "Red ribbon inside zip",
            "proof_notes": "Boarding pass in side pocket",
        },
    )
    assert claim.status_code == 201
    assert claim.json()["match_score"] >= 95.0

    approved = client.post(
        f"/api/verification/claims/{claim.json()['id']}/review",
        headers=admin_headers,
        json={"decision": "approved", "notes": "Verified"},
    )
    assert approved.status_code == 200
    assert approved.json()["status"] == "approved"
