import pytest
from my_project.config import Settings


def test_loads_database_url_successfully(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///:memory:")
    s = Settings()
    assert s.database_url == "sqlite:///:memory:"


def test_raises_error_when_db_database_url_is_missing(monkeypatch):
    monkeypatch.delenv("DATABASE_URL",raising=False )
    monkeypatch.setattr("my_project.config.load_dotenv",lambda:None)
    with pytest.raises(ValueError):
        Settings()

