import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

from app.core.logging import log_http_error, log_validation_error, setup_logging

setup_logging()

from app.core.database import engine  # noqa: E402
from app.routers import all_routers  # noqa: E402
from app.routers.health import router as health_router  # noqa: E402

API_PREFIX = "/api/v1"

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("APP | started")

    yield

    engine.dispose()
    logger.info("APP | stopped")


app = FastAPI(title="GearTrack API", lifespan=lifespan)

app.add_exception_handler(RequestValidationError, log_validation_error)
app.add_exception_handler(HTTPException, log_http_error)

for router in all_routers:
    app.include_router(router, prefix=API_PREFIX)

app.include_router(health_router)