def create_user(client):
    client.post("/auth/register", json={"username":"ram_01","email":"ram@example.com","password":"password123"})

def test_profile_update(client):
    create_user(client)
    response = client.put("/profile/api", json={"display_name":"Ram Player","bio":"Explorer"})
    assert response.status_code == 200
    assert response.json["user"]["bio"] == "Explorer"

def test_profile_requires_login(client):
    assert client.put("/profile/api", json={"bio":"x"}).status_code == 302
