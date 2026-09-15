"""
Mock auth — demo scope only, not a real auth system.

`verify-otp` accepts any 4-6 digit code and returns the user's raw UUID
as the "token." The client sends that UUID back as `X-User-Id` on
requests that need to be attached to an account. There is no signature,
no expiry, no real session — anyone who has a user's ID can act as
them.

This is a deliberate scope decision (build plan Phase 2), not an
oversight: it matches the same "mocked in F2, real when it matters"
pattern already applied to payments and notifications. If this project
ever moves past the college-capstone stage (build plan Section 1),
real auth (signed JWTs, OTP expiry, rate limiting) is a prerequisite
before any real user data touches this system — noted here so it isn't
forgotten the way the IS-code overclaiming caveat almost was.
"""
import uuid
from typing import Optional

from fastapi import Header, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User


def get_current_user_id(
    x_user_id: Optional[str] = Header(default=None),
) -> Optional[uuid.UUID]:
    """Returns None for guest requests — most endpoints allow that."""
    if x_user_id is None:
        return None
    try:
        return uuid.UUID(x_user_id)
    except ValueError:
        raise HTTPException(status_code=401, detail="Malformed X-User-Id header")


def require_current_user(
    user_id: Optional[uuid.UUID] = Depends(get_current_user_id),
    db: Session = Depends(get_db),
) -> User:
    """For endpoints that genuinely require an account, not a guest."""
    if user_id is None:
        raise HTTPException(status_code=401, detail="X-User-Id header required")
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=401, detail="Unknown user")
    return user
