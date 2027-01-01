from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routers import uploads

app = FastAPI()

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static",
)

templates = Jinja2Templates(directory="app/templates")

app.include_router(uploads.router)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/")
async def homepage(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
    )
