import os 
from dotenv import load_dotenv

class Settings:
    def __init__(self):
        load_dotenv()
        self.database_url = os.getenv("DATABASE_URL")
        self.output_dir = os.getenv("OUTPUT_DIR")
        self.log_level = os.getenv("LOG_LEVEL","INFO")
        self.allowed_tables = ["users",]
        if not self.database_url:
            raise ValueError("DATABASE_URL is not set")


