"""
Mock OTP auth. See app/deps.py for what "mock" means here and why.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import OtpRequest, OtpVerify, UserOut

router = APIRouter(prefix="/auth", tags=["auth"])

# In-memory "OTP was requested for this phone" tracking — good enough
# for a demo where the OTP is never actually checked against anything.
_otp_requested: set[str] = set()


@router.post("/request-otp")
def request_otp(body: OtpRequest):
    _otp_requested.add(body.phone)
    # Real system: call an SMS provider here. Demo: nothing to send —
    # the "OTP" is never validated in verify-otp below.
    return {"message": f"OTP sent to {body.phone} (mock — any code will verify)"}


@router.post("/verify-otp", response_model=UserOut)
def verify_otp(body: OtpVerify, db: Session = Depends(get_db)):
    # Deliberately does not check body.otp against anything — see
    # app/deps.py docstring. Find-or-create the user by phone.
    user = db.query(User).filter(User.phone == body.phone).first()
    if user is None:
        user = User(phone=body.phone)
        db.add(user)
        db.commit()
        db.refresh(user)
    return user
