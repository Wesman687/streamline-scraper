from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class AuthProfileCreate(BaseModel):
site_domain: str
mode: str
display_name: str

@router.post("")
def create_auth_profile(p: AuthProfileCreate):
# TODO: persist; secrets managed via /secrets
return {"id": "ap_1", "site_domain": p.site_domain}

@router.post("/{auth_profile_id}/login")
def login(auth_profile_id: str):
# TODO: trigger Playwright login worker (OTP may be required)
return {"status": "pending_otp_or_success"}
