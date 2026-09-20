"""Centralized logger utility for the test automation framework."""

import logging
from pathlib import Path


def get_logger(name: str = "TestAutomation") -> logging.Logger:
    """Return a configured logger with console and file handlers."""
    logger = logging.getLogger(name)

    if not logger.handlers:
        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] [%(name)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # File Handler (saved in reports/logs)
        log_dir = Path("reports/logs")
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / "automation.log"

        file_handler = logging.FileHandler(str(log_file), mode="a", encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        logger.propagate = False

    return logger
