from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from src.agents.orchestrator import Orchestrator

app = FastAPI()
templates = Jinja2Templates(directory="src/ui/templates")

orchestrator = Orchestrator()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/ask", response_class=HTMLResponse)
async def ask(request: Request):
    form = await request.form()
    query = form.get("query")
    response = orchestrator.handle(query)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "query": query,
        "response": response
    })
