
Stream-line AI — AI-Assisted Scraper Starter
This repo scaffolds a project-specific starter with:

ai_docs/ (task template, instructions, status)

docs/specs/scraper.md (API & worker spec)

.cursorrules (agent rules: schema-first, robots/ToS, auth profiles)

backend stubs (FastAPI routers/services)

frontend stubs (Next.js dashboard + fetcher)

env examples

Quick Start
Backend: cd backend && python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && uvicorn app.main:app --reload

Frontend: cd frontend && npm i && npm run dev

Next Steps
Implement DB models + Alembic migrations per docs/specs/scraper.md

Wire Jobs/Runs/Results routes to Redis workers

Add Auth Profiles + Login worker (Playwright) + Session manager

Implement LLM extraction (schema-first) + validation

Add Exports (CSV/XLSX/Sheets) + Webhooks + Email

User Authentication is handled by main server - we have an sdk to handle login/signups.
npm install @streamline/cross-app-sdk
APP ID and API key will be in .env
AUTH_SDK_README in docs folder


Stripe + Credits (wallet/ledger + idempotency)
Credit_sdk.py in backend directory and the readme is in the docs.


