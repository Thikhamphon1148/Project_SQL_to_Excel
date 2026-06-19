from pathlib import Path
from my_project.config import Settings
from my_project.database import get_engine
from my_project.repository import fetch_data
from my_project.exporter import export_to_excel, build_filename 

def main():
    settings = Settings()
    engine = get_engine(settings.database_url)
    df = fetch_data(engine, "SELECT * FROM users")
    file_path = Path(settings.output_dir) / build_filename()
    export_to_excel(df, file_path)

if __name__ == "__main__":
        main()


