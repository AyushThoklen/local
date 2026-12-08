def test_google_oauth_disabled_without_credentials(client):
    response = client.get("/auth/google")
    assert response.status_code == 503
