from my_project.config import Settings
from my_project.database import get_engine
from my_project.repository import fetch_data
from my_project.exporter import export_to_excel
from my_project.cli import ask_table, show_result, ask_save_path
from alive_progress import alive_bar

def main():
    settings = Settings()
    table = ask_table(settings.allowed_tables)
    file_path = ask_save_path()
    with alive_bar(3, title="SQL > Excel") as bar:
        engine = get_engine(settings.database_url)
        bar()
        df = fetch_data(engine, f"SELECT * FROM {table}")
        bar()
        export_to_excel(df, file_path)
        bar()
    show_result(len(df), file_path)    


if __name__ == "__main__":
        main()


