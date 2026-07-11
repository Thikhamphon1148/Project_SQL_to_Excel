from fastapi import APIRouter, Depends

from my_project.config import Settings
from my_project.history import read_history
from my_project.web.dependencies import get_settings

router = APIRouter()


@router.get("/history")
def history(settings: Settings = Depends(get_settings)):
    return read_history(settings.output_dir)
