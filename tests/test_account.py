def create_user(client):
    client.post("/auth/register", json={"username":"ram_03","email":"ram3@example.com","password":"password123"})

def test_account_deletion_requires_confirmation(client):
    create_user(client)
    response = client.delete("/account/api", json={"password":"password123","confirmation":"no"})
    assert response.status_code == 400

def test_account_deletion_success(client):
    create_user(client)
    response = client.delete("/account/api", json={"password":"password123","confirmation":"DELETE"})
    assert response.status_code == 200
    assert client.get("/profile/api").status_code == 302
