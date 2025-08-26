from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import jobs, runs, auth_profiles, exports, webhooks

app = FastAPI(title="Stream-line AI Scraper API", version="1.0.0")

app.add_middleware(
CORSMiddleware,
allow_origins=[""], # tighten for production
allow_credentials=True,
allow_methods=[""],
allow_headers=["*"],
)

app.include_router(jobs.router, prefix="/api/v1/jobs", tags=["jobs"])
app.include_router(runs.router, prefix="/api/v1/runs", tags=["runs"])
app.include_router(exports.router, prefix="/api/v1/exports", tags=["exports"])
app.include_router(webhooks.router, prefix="/api/v1/webhooks", tags=["webhooks"])
app.include_router(auth_profiles.router, prefix="/api/v1/auth-profiles", tags=["auth-profiles"])

@app.get("/api/health")
def health():
return {"ok": True}
