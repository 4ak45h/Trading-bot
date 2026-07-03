"""Binance Futures client creation utilities."""

from __future__ import annotations

import os
from pathlib import Path

from binance.client import Client
from dotenv import load_dotenv


def _find_project_root(start_path: Path) -> Path:
    """Locate the project root by walking up until common project files are found."""
    current = start_path.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / ".env.example").exists() or (candidate / "requirements.txt").exists() or (candidate / "README.md").exists():
            return candidate
    return current


def create_client() -> Client:
    """Create a Binance Futures client using environment variables."""
    project_root = _find_project_root(Path(__file__).resolve())
    dotenv_path = project_root / ".env"
    load_dotenv(dotenv_path=dotenv_path, override=False)

    api_key = os.getenv("API_KEY", "").strip()
    api_secret = os.getenv("API_SECRET", "").strip()

    if not api_key or not api_secret:
        raise ValueError("Missing API_KEY or API_SECRET in .env file.")

    return Client(api_key=api_key, api_secret=api_secret, testnet=True)
