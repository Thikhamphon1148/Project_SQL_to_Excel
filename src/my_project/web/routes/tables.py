from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates

from my_project.config import Settings
from my_project.web.dependencies import get_settings

router = APIRouter()
templates = Jinja2Templates(directory="src/my_project/web/templates")


@router.get("/")
def index(request: Request, settings: Settings = Depends(get_settings)):
    return templates.TemplateResponse(request, "index.html", {"allowed_tables": settings.allowed_tables})