"""Standalone FastAPI application for YouTube monitoring.

Run from the parent directory of the cloned repository:
    uvicorn crawler.integrations.youtube.app:app --reload
"""
from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from crawler.integrations.youtube.router import router
from crawler.integrations.youtube.runtime import start_youtube_service, stop_youtube_service

DASHBOARD_DIR = Path(__file__).resolve().parent / "dashboard"


@asynccontextmanager
async def lifespan(_: FastAPI):
    start_youtube_service()
    try:
        yield
    finally:
        stop_youtube_service()


app = FastAPI(title="Crawler · YouTube Intelligence", description="YouTube 频道监控、视频采集与信息流管理 API", lifespan=lifespan)
app.include_router(router)
app.mount("/youtube-assets", StaticFiles(directory=DASHBOARD_DIR), name="youtube-assets")


@app.get("/", include_in_schema=False)
@app.get("/youtube", include_in_schema=False)
def dashboard() -> FileResponse:
    return FileResponse(DASHBOARD_DIR / "index.html")
