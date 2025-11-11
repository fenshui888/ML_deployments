import logging as log
import sys
from types import FrameType
from typing import List, cast
from loguru import logger
from pydantic import AnyHttpUrl, BaseSettings


class LoggingSettings(BaseSettings):
    LOGGING_LEVEL: int = log.INFO


class Settings(BaseSettings):

    API_V1_STR: str = "/api/v1"

    log: LoggingSettings = LoggingSettings()
    # for filter and save hostport
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = [
        "http://localhost:3000", # type: ignore
        "http://localhost:8000", # type: ignore
        "http://localhost:3000", # type: ignore
        "http://localhost:8000", # type: ignore
    ]

    PROJECT_NAME: str = "House price prediction API"


    class Config:
        case_sensitive = True


class InterceptHandler(log.Handler):

    def emit(self, record: log.LogRecord) -> None:

        try:
            level = logger.level(record.levelname).name

        except ValueError:
            level = str(record.levelno)

        frame, depth = log.currentframe(), 2
        while frame.f_code.co_filename == log.__file__:
            frame = cast(FrameType, frame.f_back)

            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage()
        )


def setup_app_logging(config: Settings) -> None:

    LOGGERS = ("uvicorn.asqi", "uvicorn.access")

    log.getLogger().handlers = [InterceptHandler()]

    for logger_name in LOGGERS:
        logging_logger = log.getLogger(logger_name)
        logging_logger.handlers = [InterceptHandler(level=config.log.LOGGING_LEVEL)]
    logger.configure(
        handlers=[{"sink": sys.stderr, "level": config.log.LOGGING_LEVEL}]
    )


settings = Settings()
