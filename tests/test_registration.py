def test_register_creates_user_and_logs_in(client):
    response = client.post("/auth/register", json={
        "username": "ram_player", "email": "ram@example.com", "password": "securepass123"
    })
    assert response.status_code == 201
    assert response.json["user"]["username"] == "ram_player"
    assert client.get("/profile/api").status_code == 200

def test_register_rejects_duplicate_email(client):
    payload = {"username": "player_one", "email": "same@example.com", "password": "securepass123"}
    assert client.post("/auth/register", json=payload).status_code == 201
    payload["username"] = "player_two"
    assert client.post("/auth/register", json=payload).status_code == 400

def test_register_rejects_short_password(client):
    response = client.post("/auth/register", json={
        "username": "player_one", "email": "a@example.com", "password": "123"
    })
    assert response.status_code == 400
