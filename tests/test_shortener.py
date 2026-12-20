import pytest

from app.main import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_shorten_and_redirect(client):
    resp = client.post("/shorten", json={"url": "https://example.com"})
    assert resp.status_code == 201
    code = resp.get_json()["code"]

    redirect_resp = client.get(f"/{code}")
    assert redirect_resp.status_code == 302
    assert redirect_resp.headers["Location"] == "https://example.com"


def test_invalid_url_rejected(client):
    resp = client.post("/shorten", json={"url": "not-a-url"})
    assert resp.status_code == 400


def test_unknown_code_returns_404(client):
    assert client.get("/doesnotexist").status_code == 404