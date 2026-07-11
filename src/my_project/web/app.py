
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from my_project.web.routes import export, history, preview, tables

app = FastAPI()
app.mount("/static", StaticFiles(directory="src/my_project/web/static"), name="static")
app.include_router(export.router)
app.include_router(tables.router)
app.include_router(preview.router)
app.include_router(history.router)
