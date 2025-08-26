from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class WebhookCreate(BaseModel):
url: str
secret: str

@router.post("")
def create_webhook(payload: WebhookCreate):
# TODO: persist webhook; verify URL format
return {"id": "whk_1", "active": True}
