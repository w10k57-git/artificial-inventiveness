import logging
import os

import colorlog

log = logging.getLogger(__name__)


def setup_logging():
    # Set the PYDANTIC_AI_NO_BANNER environment variable to suppress the Pydantic AI banner
    os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")
    root_logger = logging.getLogger()

    # Don't add handlers if they already exist (prevents duplicate logs)
    if root_logger.handlers:
        return

    handler = colorlog.StreamHandler()
    handler.setFormatter(
        colorlog.ColoredFormatter(
            "%(log_color)s%(levelname)s:%(reset)s %(asctime)s [%(name)s] %(message)s",
            log_colors={
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "red,bg_white",
            },
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )

    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(handler)
