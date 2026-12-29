import pytest
from fastapi.testclient import TestClient

from backend.main import app
from backend.storage import LocalStorage, get_storage


@pytest.fixture
def client(tmp_path):
    app.dependency_overrides[get_storage] = lambda: LocalStorage(tmp_path)
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_upload_csv_creates_import(client):
    response = client.post(
        "/api/imports",
        files={"file": ("members.csv", b"name,email\nAna,ana@example.com\n", "text/csv")},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["original_filename"] == "members.csv"
    assert body["status"] == "uploaded"

    fetched = client.get(f"/api/imports/{body['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["id"] == body["id"]


def test_upload_rejects_unsupported_file_type(client):
    response = client.post(
        "/api/imports",
        files={"file": ("notes.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 400


def test_get_unknown_import_returns_404(client):
    response = client.get("/api/imports/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404