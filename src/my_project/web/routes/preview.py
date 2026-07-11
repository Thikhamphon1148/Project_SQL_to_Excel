from fastapi import APIRouter, Depends, HTTPException

from my_project.config import Settings
from my_project.repository import fetch_data
from my_project.web.dependencies import get_engine_dependency, get_settings

router = APIRouter()


@router.get("/preview")
def preview(
    table: str,
    engine=Depends(get_engine_dependency),
    settings: Settings = Depends(get_settings),
):
    if table not in settings.allowed_tables:
        raise HTTPException(status_code=400, detail="ตารางไม่ถูกต้อง")

    df = fetch_data(engine, f"SELECT * FROM {table}")

    return {
        "columns": list(df.columns),
        "rows": df.head(5).to_dict(orient="records"),
        "total": len(df),
    }
