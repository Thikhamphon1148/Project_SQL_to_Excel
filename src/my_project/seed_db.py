
from sqlalchemy import create_engine, text
from my_project.config import Settings
settings = Settings()
engine = create_engine(settings.database_url)
with engine.connect() as conn:
    conn.execute(text("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE
);"""))

    conn.execute(text("INSERT INTO users (id, name, email)values (:id, :name, :email)"),              
[
{  
    "id": 1,
    "name": "John Doe",
    "email": "john.doe@example.com"
},
{
    "id": 2,
    "name": "Jane Smith",
    "email": "jane.smith@example.com"   
},
{
    "id": 3,
    "name": "Alice Johnson",
    "email": "alice.johnson@example.com"
}
])
                      
    conn.commit()
