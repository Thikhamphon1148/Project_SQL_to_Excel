import os
import pytest
import pandas as pd
from my_project.exporter import export_to_excel
from datetime import date
from my_project.exporter import build_filename
def test_export_to_excel_creates_file(tmp_path):
    data = {
        "id" : [1,2,3],
        "name" : ["A","B","C"]

    }
    # convert to dataframe 
    df = pd.DataFrame(data) 
    
    # define file path 
    file_path = tmp_path / "test.xlsx" 
    export_to_excel(df,file_path) 
    
    assert os.path.exists(file_path) 
    
    assert os.path.getsize(file_path) > 0


def test_export_to_excel_skips_empty_dataframe(tmp_path):
    # DataFrame ว่าง: มี column แต่ไม่มี row (0 rows)
    df = pd.DataFrame(columns=["id", "name"])

    file_path = tmp_path / "empty.xlsx"
    export_to_excel(df, file_path)

    # คาดหวัง: ไม่มีไฟล์ถูกสร้างเลย (NFR-R-003 / UC-003)
    assert not os.path.exists(file_path)


def test_export_to_excel_creates_output_dir_if_missing(tmp_path):
    df = pd.DataFrame({"id": [1, 2], "name": ["A", "B"]})

    # ชี้ไปที่ subdir ที่ยังไม่มีอยู่
    nested_dir = tmp_path / "new_folder" / "output"
    file_path = nested_dir / "report.xlsx"

    export_to_excel(df, file_path)

    # คาดหวัง: dir ถูกสร้างและมีไฟล์อยู่ใน dir นั้น (NFR-R-002)
    assert nested_dir.exists()
    assert file_path.exists()
    
def test_export_to_excel_header_matches_columns(tmp_path):
    df=pd.DataFrame({
        "id" : [1,2,3],
        "name" : ["A","B","C"],
        "email" : ["A@example.com","B@example.com","C@example.com"]
    })
    file_path = tmp_path / "test.xlsx" 
    export_to_excel(df,file_path) 

    # อ่านไฟล์ที่ถูกสร้างขึ้นมาใหม่
    result = pd.read_excel(file_path)

    # คาดหวัง: header ในไฟล์ตรงกับ columns ของ DataFrame ต้นฉบับ
    assert list(result.columns) == list(df.columns)

def test_build_filename_has_today_date():
    result = build_filename()
    today = date.today().strftime("%Y-%m-%d")
    assert result == f"report_{today}.xlsx"