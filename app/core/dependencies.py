import logging

from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyCookie
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import decode_access_token
from app.models import User

logger = logging.getLogger(__name__)

COOKIE_NAME = "access_token"

cookie_scheme = APIKeyCookie(name=COOKIE_NAME, auto_error=False)


def get_current_user(
    token: str | None = Depends(cookie_scheme),
    db: Session = Depends(get_db),
) -> User:
    payload = decode_access_token(token) if token else None
    if not payload:
        logger.warning("AUTH | status=failed | reason=missing, invalid or expired token")
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Not authenticated")

    user = db.get(User, int(payload["sub"]))
    if not user:
        logger.warning("AUTH | status=failed | reason=user not found")
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Not authenticated")

    return user