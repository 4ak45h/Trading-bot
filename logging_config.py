"""Central logging configuration for the trading bot."""

from __future__ import annotations

import logging
from pathlib import Path


def _find_project_root(start_path: Path) -> Path:
    """Locate the project root by walking up until a marker file is found."""
    current = start_path.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / ".env.example").exists() or (candidate / "requirements.txt").exists() or (candidate / "README.md").exists():
            return candidate
    return current


def setup_logging() -> logging.Logger:
    """Configure file-based logging for API traffic and errors."""
    project_root = _find_project_root(Path(__file__).resolve())
    log_dir = project_root / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    log_file = log_dir / "trading.log"

    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if not any(isinstance(handler, logging.FileHandler) and handler.baseFilename == str(log_file.resolve()) for handler in logger.handlers):
        handler = logging.FileHandler(log_file, encoding="utf-8")
        handler.setLevel(logging.INFO)
        handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
        logger.addHandler(handler)

    return logger


logger = setup_logging()
