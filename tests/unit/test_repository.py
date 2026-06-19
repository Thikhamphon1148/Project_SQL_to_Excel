
from _pytest import warning_types
import pytest
import pandas as pd

from sqlalchemy import text 
from my_project.repository import fetch_data

def test_fetch_data_returns_dataframe(engine):
   with engine.begin() as conn:
    conn.execute(text("CREATE TABLE Customers (ID INT,Name VARCHAR(50), Email VARCHAR(50))"))
    conn.execute(text("INSERT INTO Customers (ID,Name,Email) VALUES (1,'John Doe','[EMAIL_ADDRESS]')")) 
        
    query = "SELECT * FROM Customers"
    df = fetch_data(engine,query)
    assert isinstance(df,pd.DataFrame)
    assert len(df) == 1
def test_fetch_data_raises_error_on_invliad_query(engine):
    with pytest.raises(Exception):
        fetch_data(engine,"SELECT * FROM non_existent_table")
        