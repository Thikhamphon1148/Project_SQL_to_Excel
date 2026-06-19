import logging
from pathlib import Path
from datetime import date
import pandas as pd

logger = logging.getLogger(__name__)


def export_to_excel(df, file_path):
    """Export a DataFrame to an .xlsx file.

    ถ้า DataFrame ว่าง (0 rows) จะไม่สร้างไฟล์ แต่จะ log warning แทน
    (ตาม NFR-R-003 / UC-003).

    Args:
        df: pandas DataFrame ที่ต้องการ export
        file_path: path ปลายทางของไฟล์ .xlsx
    """
    # Guard clause: ไม่มีข้อมูล -> ไม่สร้างไฟล์เปล่า
    if df.empty:
        logger.warning("ไม่พบข้อมูล — ไม่มีการสร้างไฟล์ Excel")
        return

    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(file_path, index=False)

def build_filename():
    today = date.today().strftime("%Y-%m-%d")
    return f"report_{today}.xlsx"