from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

# Example usage of the logger in the main automation code
# logger = get_logger("mars_air")
# logger.info("Starting automation")
# logger.error("Something failed")

class AutomationLogger:
    """Create a reusable logger for automation actions.

    This logger writes both to the console and to a rotating file, ensuring
    automation events are preserved across runs.
    """

    DEFAULT_FORMAT = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    DEFAULT_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

    def __init__(
        self,
        name: str,
        log_dir: str | Path = "logs",
        file_name: str | None = None,
        level: int = logging.INFO,
        max_bytes: int = 10_485_760,
        backup_count: int = 5,
    ) -> None:
        self.name = name
        self.log_dir = Path(log_dir)
        self.file_name = file_name or f"{name}.log"
        self.level = level
        self.max_bytes = max_bytes
        self.backup_count = backup_count
        self.logger = logging.getLogger(name)
        self.logger.setLevel(self.level)
        self._configure_handlers()

    def _configure_handlers(self) -> None:
        if self.logger.handlers:
            return

        self.log_dir.mkdir(parents=True, exist_ok=True)
        file_path = self.log_dir / self.file_name

        formatter = logging.Formatter(self.DEFAULT_FORMAT, self.DEFAULT_DATE_FORMAT)

        file_handler = RotatingFileHandler(
            filename=file_path,
            maxBytes=self.max_bytes,
            backupCount=self.backup_count,
            encoding="utf-8",
        )
        file_handler.setLevel(self.level)
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setLevel(self.level)
        console_handler.setFormatter(formatter)

        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        self.logger.propagate = False

    def get_logger(self) -> logging.Logger:
        """Return the configured logger instance."""
        return self.logger

    def log_action(self, action: str, details: str | None = None, level: int = logging.INFO) -> None:
        """Log a high-level automation action."""
        message = action if details is None else f"{action} | {details}"
        self.logger.log(level, message)

    def log_exception(self, message: str, exc: Exception | None = None) -> None:
        """Log an exception with traceback information."""
        if exc is not None:
            self.logger.exception(f"{message}: {exc}")
        else:
            self.logger.exception(message)


def get_logger(
    name: str,
    log_dir: str | Path = "logs",
    file_name: str | None = None,
    level: int = logging.INFO,
    max_bytes: int = 10_485_760,
    backup_count: int = 5,
) -> logging.Logger:
    """Create and return a configured automation logger."""
    return AutomationLogger(
        name=name,
        log_dir=log_dir,
        file_name=file_name,
        level=level,
        max_bytes=max_bytes,
        backup_count=backup_count,
    ).get_logger()
