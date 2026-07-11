import io

import pytest
from fastapi.testclient import TestClient
from openpyxl import load_workbook
from sqlalchemy import text

from my_project.database import get_engine
from my_project.web.app import app
from my_project.web.dependencies import get_engine_dependency, get_settings


@pytest.fixture
def seeded_engine(tmp_path):
    db_path = tmp_path / "test.db"
    engine = get_engine(f"sqlite:///{db_path}")
    with engine.connect() as conn:
        conn.execute(text("CREATE TABLE users (id INTEGER, name TEXT)"))
        conn.execute(text("INSERT INTO users VALUES (1, 'John Doe')"))
        conn.commit()
    return engine


@pytest.fixture
def client(seeded_engine, tmp_path):
    class FakeSettings:
        database_url = "sqlite:///:memory:"
        output_dir = str(tmp_path)
        log_level = "INFO"
        allowed_tables = ["users"]

    app.dependency_overrides[get_settings] = lambda: FakeSettings()
    app.dependency_overrides[get_engine_dependency] = lambda: seeded_engine
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_full_pipeline_request_to_downloaded_excel(client):
    index_response = client.get("/")
    assert index_response.status_code == 200
    assert "users" in index_response.text

    export_response = client.post("/export", data={"table": "users"})
    assert export_response.status_code == 200

    workbook = load_workbook(io.BytesIO(export_response.content))
    sheet = workbook.active
    rows = list(sheet.iter_rows(values_only=True))
    assert rows == [("id", "name"), (1, "John Doe")]
