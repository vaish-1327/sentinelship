import os
import sys

import pytest

# Set a test password before the app is imported.
os.environ["ADMIN_PASSWORD"] = "test-pass"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from app import app  # noqa: E402


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_home_redirects_to_login(client):
    response = client.get("/")
    assert response.status_code == 302


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.json == {"status": "ok"}


def test_login_success(client):
    response = client.post("/login", data={"username": "admin", "password": "test-pass"})
    assert response.status_code == 200
    assert b"Welcome, admin!" in response.data


def test_login_wrong_password(client):
    response = client.post("/login", data={"username": "admin", "password": "wrong"})
    assert response.status_code == 401
    assert b"Invalid username or password" in response.data


def test_login_unknown_user(client):
    response = client.post("/login", data={"username": "hacker", "password": "x"})
    assert response.status_code == 401