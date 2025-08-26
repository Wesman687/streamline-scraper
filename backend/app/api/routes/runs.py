from fastapi import APIRouter
router = APIRouter()

@router.get("/{run_id}")
def get_run(run_id: str):
# TODO: return run status
return {"id": run_id, "status": "running"}

@router.get("/{run_id}/results")
def get_results(run_id: str, cursor: str | None = None, limit: int = 50):
# TODO: page results
return {"data": [], "next_cursor": None}
