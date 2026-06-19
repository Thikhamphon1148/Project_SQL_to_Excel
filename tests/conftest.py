import pytest
from sqlalchemy import text

# pyrefly: ignore [missing-import]
from  my_project.database import get_engine

@pytest.fixture
def engine():
    eng = get_engine('sqlite:///:memory:')
    return eng 
        
        

