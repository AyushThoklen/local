from app.models import User
from app.extensions import db

def test_reset_token_updates_password(client, app):
    client.post("/auth/register", json={"username":"ram_02","email":"ram2@example.com","password":"oldpassword"})
    with app.app_context():
        user = User.query.filter_by(email="ram2@example.com").first()
        from app.utils import make_reset_token
        token = make_reset_token(user.id)
    response = client.post(f"/password/reset/{token}", json={"password":"newpassword123"})
    assert response.status_code == 200
    client.post("/auth/logout")
    assert client.post("/auth/login", json={"identity":"ram2@example.com","password":"newpassword123"}).status_code == 200

def test_forgot_password_does_not_reveal_unknown_email(client):
    response = client.post("/password/forgot", json={"email":"missing@example.com"})
    assert response.status_code == 200
    assert "development_token" not in response.json
