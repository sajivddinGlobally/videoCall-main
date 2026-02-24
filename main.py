import os
from fastapi import FastAPI, Request, WebSocket, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from database import *
from auth.guest import guest_login
from ws.socket import websocket_handler

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI()

templates = Jinja2Templates(
    directory=os.path.join(BASE_DIR, "templates")
)

app.mount(
    "/static",
    StaticFiles(directory=os.path.join(BASE_DIR, "static")),
    name="static"
)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

@app.post("/auth/guest")
async def guest(req: Request):
    data = await req.json()

    name = data.get("name")
    gender = data.get("gender")

    if not name or not gender:
        raise HTTPException(400, "name and gender required")

    token = guest_login(
        name,
        gender,
        req.client.host
    )

    return {"token": token}

@app.websocket("/ws")
async def ws(ws: WebSocket):
    await websocket_handler(ws)
