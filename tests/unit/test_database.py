import pytest
from sqlalchemy import Engine
from my_project.database import get_engine


def test_create_engine_successfully():
    url = "sqlite:///:memory:"
    engine = get_engine(url)

    assert isinstance(engine,Engine)

