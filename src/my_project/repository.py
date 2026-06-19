import pandas as pd 
from sqlalchemy import text 

def fetch_data(engine,query):
    with engine.connect() as conn:
    
        df = pd.read_sql_query(query,con=conn) 
        return df 
        