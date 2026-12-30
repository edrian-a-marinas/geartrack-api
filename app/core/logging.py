import logging

from fastapi import Request
from fastapi.exception_handlers import http_exception_handler, request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

logger = logging.getLogger(__name__)


def setup_logging() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s:     %(name)s - %(message)s")


async def log_validation_error(request: Request, exc: RequestValidationError):
    logger.warning("VALIDATION | %s %s | errors=%d", request.method, request.url.path, len(exc.errors()))
    return await request_validation_exception_handler(request, exc)


async def log_http_error(request: Request, exc: HTTPException):
    logger.warning("HTTP | %s %s | status=%d | detail=%s", request.method, request.url.path, exc.status_code, exc.detail)
    return await http_exception_handler(request, exc)