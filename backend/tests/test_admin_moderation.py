def test_admin_endpoints_enforce_role(client):
    owner_reg = client.post(
        "/api/auth/register",
        json={"full_name": "Owner", "email": "o_adm@findback.io", "password": "password123", "role": "owner"},
    )
    owner_headers = {"Authorization": f"Bearer {owner_reg.json()['access_token']}"}
    assert client.get("/api/admin/users", headers=owner_headers).status_code == 403

    admin_reg = client.post(
        "/api/auth/register",
        json={"full_name": "Admin", "email": "a_adm@findback.io", "password": "password123", "role": "admin"},
    )
    admin_headers = {"Authorization": f"Bearer {admin_reg.json()['access_token']}"}
    users_res = client.get("/api/admin/users", headers=admin_headers)
    assert users_res.status_code == 200
    assert len(users_res.json()) == 2
