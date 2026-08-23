from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn

app = FastAPI(
    title="Modern Python Application",
    description="FastAPI CI/CD application with GitHub Actions and Kubernetes",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "application": "Modern Python Application",
        "version": "1.0.0"
    }


@app.get("/api/info")
async def info():
    return {
        "application": "Modern Python FastAPI",
        "framework": "FastAPI",
        "language": "Python",
        "container": "Docker",
        "ci_cd": "GitHub Actions",
        "orchestration": "Kubernetes",
        "status": "running"
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)