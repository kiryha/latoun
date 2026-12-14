"""Public deployment must resolve assemblies without exposing admin operations."""

import pytest

from app.config import settings


@pytest.fixture()
def preview(client, monkeypatch):
    monkeypatch.setattr(settings, "read_only", True)
    return client


def test_preview_catalog_and_render_work(preview):
    assert preview.get("/api/health").status_code == 200
    catalog = preview.get("/api/catalog").json()
    response = preview.post("/api/render/resolve", json={
        "gang_count": 1,
        "modules": [{"slot_number": 1, "module_type": "switch"}],
        "finish_scheme": catalog["finish_schemes"][0]["code"],
    })
    assert response.status_code == 200
    assert response.json()["assets"]


@pytest.mark.parametrize("method,path", [
    ("POST", "/api/materials"),
    ("PUT", "/api/wall-plates/asset-manifest"),
    ("POST", "/api/wall-plates/convert-parts"),
    ("DELETE", "/api/assignment-states/1"),
    ("GET", "/api/materials"),
    ("GET", "/api/wall-plates/parts"),
    ("POST", "/api/future-admin-route"),
    ("POST", "/api/render/resolve/"),
])
def test_preview_denies_admin_and_unknown_operations(preview, method, path):
    assert preview.request(method, path, json={}).status_code == 403
