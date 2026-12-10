from fastapi.testclient import TestClient

from main import app


def test_health():
    # "with" runs the startup event, which creates the DB table
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"postgres": "ok", "redis": "ok"}


def test_shorten_then_redirect():
    with TestClient(app) as client:
        # 1. create a short link
        response = client.post("/shorten", json={"url": "https://google.com/"})
        assert response.status_code == 201
        code = response.json()["code"]

        # 2. visiting it should redirect to the original URL
        response = client.get(f"/{code}", follow_redirects=False)
        assert response.status_code == 307
        assert response.headers["location"] == "https://google.com/"


def test_unknown_code_returns_404():
    with TestClient(app) as client:
        response = client.get("/doesnotexist", follow_redirects=False)
        assert response.status_code == 404