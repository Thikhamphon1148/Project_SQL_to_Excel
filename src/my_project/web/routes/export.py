from pathlib import Path

from fastapi import APIRouter, Depends, Form, HTTPException

from fastapi.responses import FileResponse

from my_project.config import Settings
from my_project.exporter import build_filename, export_to_excel
from my_project.history import append_history
from my_project.repository import fetch_data
from my_project.web.dependencies import get_engine_dependency, get_settings

router = APIRouter()


@router.post("/export")
def export(
    table: str = Form(...),
    engine=Depends(get_engine_dependency),
    settings: Settings = Depends(get_settings),
):
    if table not in settings.allowed_tables:
        raise HTTPException(status_code=400, detail="ตารางไม่ถูกต้อง")

    try:
        df = fetch_data(engine, f"SELECT * FROM {table}")
    except Exception as e:
        append_history(
            settings.output_dir,
            {
                "file_name": "-",
                "table": table,
                "row_count": 0,
                "status": "error",
                "detail": "เชื่อมต่อฐานข้อมูลไม่สำเร็จ",
            },
        )
        raise HTTPException(status_code=500, detail="เชื่อมต่อฐานข้อมูลไม่สำเร็จ") from e

    file_path = Path(settings.output_dir) / build_filename()
    export_to_excel(df, file_path)

    append_history(
        settings.output_dir,
        {
            "file_name": file_path.name,
            "table": table,
            "row_count": len(df),
            "status": "success",
            "detail": f"{table} · {len(df)} แถว",
        },
    )

    return FileResponse(
        path=file_path,
        filename=file_path.name,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
