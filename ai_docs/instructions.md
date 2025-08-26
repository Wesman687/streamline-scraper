# Stream-line AI — Scraper Project Instructions

This doc explains how to work in the **AI-assisted scraping** codebase, keep quality high, and collaborate with AI agents.

## 1) Objectives
- Extract structured data (Products, Job Listings, etc.) from multiple pagination styles.
- Support Smart Auth (cookies/password/OAuth) securely.
- Save runs/results to Postgres; queue with Redis.
- Deliver to apps (sync/async), customer dashboards, exports (CSV/XLSX/Sheets).
- Schedules, webhooks (HMAC) & email (POST https://server.stream-lineai.com/email).
- Credits metering (Stripe) with idempotent ledger.

## 2) Routing & UX
- Frontend requests go through `api.` → backend `/api`.
- Email endpoints always hit production over HTTPS.
- Use modal components for notifications/errors (never `alert()`).

## 3) Folder Shape (high level)
frontend/: components/, hooks/, types/, services/, lib/fetcher.ts, app/
backend/: app/api/routes/, core/, db/, models/, schemas/, services/
docs/: specs/scraper.md; architecture.mermaid; technical.md
ai_docs/: task_template.md; instructions.md; status.md; agents/

## 4) Scraper SOP
1. Fetch HTML (HttpFetcher / Headless when required) with robots.txt checks.
2. Segment DOM into logical blocks.
3. LLM extraction with JSON Schema for target entity; produce VALID JSON only.
4. Validate/repair; de-dupe via hash; persist to DB; charge credits.
5. Deliver (API sync/async, exports, webhooks/email).

## 5) Smart Auth SOP
- Create auth_profile; store secrets encrypted; run login worker if needed (OTP modal supported).
- Session manager reuses Playwright storageState / cookie jars with short TTL; fast revoke.

## 6) Credits & Billing
- Charge per page fetched, per item extracted, multipliers for headless/schedules/exports.
- Idempotent ledger entries per run; admin adjustments with reason codes.

## 7) Tasks & Agents
- Search for an existing task; if missing, create one from task_template.md.
- Agents must ASK before updating this file or pricing.
- Update ai_docs/status.md after major changes.

## 8) Security & Compliance
- require user attestation for access rights.
- No secrets in repo; env vars only; HTTPS; minimal PII in logs.

## 9) Quality
- TS strict; no `any`. Pydantic validation. Tests for routes/services.
- Small files/components; reusable hooks/types/services.

## 10) Dev Quickstart
Backend (Windows):
  cd backend; python -m venv venv; venv\Scripts\activate; pip install -r requirements.txt; uvicorn app.main:app --reload
Frontend:
  cd frontend; npm i; npm run dev
