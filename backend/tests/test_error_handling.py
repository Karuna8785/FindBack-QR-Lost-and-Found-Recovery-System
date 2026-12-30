def test_not_found_qr_and_item_errors(client):
    assert client.get("/api/qr/FB-INVALID-0000/scan").status_code == 404
    assert client.get("/api/qr/FB-INVALID-0000/png").status_code == 404
    assert client.get("/api/messages/FB-INVALID-0000").status_code == 404
