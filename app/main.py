from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlmodel import Session, select

from app.database import engine
from app.models import Store, Item

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/")
def home(request: Request):
    with Session(engine) as session:
        stores = session.exec(select(Store)).all()
        items = session.exec(select(Item)).all()
        return templates.TemplateResponse(
            request, "index.html", {"stores": stores, "items": items}
        )