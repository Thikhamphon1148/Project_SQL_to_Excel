import pandas as pd
import pytest
from fastapi.testclient import TestClient

from my_project.web.app import app
from my_project.web.dependencies import get_engine_dependency, get_settings


@pytest.fixture
def client(tmp_path):
    class FakeSettings:
        database_url = "sqlite:///:memory:"
        output_dir = str(tmp_path)
        log_level = "INFO"
        allowed_tables = ["fake_table_for_di_check"]

    app.dependency_overrides[get_settings] = lambda: FakeSettings()
    app.dependency_overrides[get_engine_dependency] = lambda: None
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_get_index_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "fake_table_for_di_check" in response.text


def test_post_export_with_valid_table_returns_excel_file(client, monkeypatch):
    fake_df = pd.DataFrame({"id": [1], "name": ["John"]})
    monkeypatch.setattr("my_project.web.routes.export.fetch_data", lambda engine, query: fake_df)

    response = client.post("/export", data={"table": "fake_table_for_di_check"})

    assert response.status_code == 200
    assert response.headers["content-type"] == (
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


def test_post_export_with_invalid_table_returns_400(client):
    response = client.post("/export", data={"table": "drop_table"})
    assert response.status_code == 400
