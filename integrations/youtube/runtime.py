"""Standalone lifecycle helpers for the YouTube integration."""

from __future__ import annotations

from pathlib import Path

from crawler.integrations.youtube.service import YouTubeService

_service: YouTubeService | None = None


def start_youtube_service(data_dir: str | None = None) -> YouTubeService:
    global _service
    if _service is None:
        resolved_data_dir = data_dir or (Path(__file__).resolve().parents[2] / "data" / "youtube")
        _service = YouTubeService(data_dir=resolved_data_dir)
    return _service


def stop_youtube_service() -> None:
    global _service
    if _service is not None:
        _service.stop()
        _service = None


def require_youtube() -> YouTubeService:
    if _service is None:
        raise RuntimeError("YouTube service has not been started")
    return _service
