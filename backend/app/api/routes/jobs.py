from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional, Literal

router = APIRouter()

class JobCreate(BaseModel):
target_url: str
pagination_type: Optional[Literal["auto","page_numbers","cursor","load_more","infinite"]] = "auto"
extractor_schema_id: str
options: Optional[dict] = None
auth_profile_id: Optional[str] = None

@router.post("")
def create_job(payload: JobCreate):
# TODO: persist job; validate robots/ToS; return job id
return {"id": "job_123", "active": True}

@router.post("/{job_id}/run")
def run_job(job_id: str):
# TODO: enqueue run
return {"run_id": "run_456", "status": "queued"}
