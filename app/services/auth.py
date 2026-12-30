import logging

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import verify_password
from app.models import User
from app.schemas.auth import LoginRequest

logger = logging.getLogger(__name__)


def login_user(data: LoginRequest, db: Session) -> User:
    user = db.scalar(select(User).where(User.username == data.username))

    if not user:
        logger.warning("LOGIN | username=%s | status=failed | reason=user not found", data.username)
        raise ValueError("Invalid credentials")

    if not verify_password(data.password, user.password_hash):
        logger.warning("LOGIN | username=%s | status=failed | reason=invalid password", data.username)
        raise ValueError("Invalid credentials")

    logger.info("LOGIN | username=%s | status=success", user.username)
    return user

def logout_user() -> None:
    logger.info("LOGOUT | status=success")