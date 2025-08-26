# Scraper API & Worker Spec (Stream-line AI)

## Entities
- **Job**: a configured scraping task
- **Run**: one execution of a job
- **Result**: one extracted item from a run
- **Export**: generated file or Sheets sync
- **Auth Profile**: credentials/cookies
- **Wallet & Ledger**: credits

## Compliance
- Enforce robots.txt/ToS. If disallowed or blocked (CAPTCHA), stop and notify.
- User attestation required for rights to access/process target data.

## Credits (metering)
- base_per_page, per_item, headless_multiplier, schedule_fee, export_fee
- Idempotent ledger write per run_idempotency_key.

---

## Jobs
### POST /api/v1/jobs
Create a job.
```json
{
  "target_url": "https://example.com/products",
  "pagination_type": "auto|page_numbers|cursor|load_more|infinite",
  "extractor_schema_id": "product-v1",
  "options": { "max_pages": 5, "politeness_delay_ms": 800 },
  "auth_profile_id": null
}
→ 201 Created

json
Copy
Edit
{ "id": "job_123", "user_id": "usr_1", "active": true, "created_at": "2025-08-25T22:10:00Z" }
GET /api/v1/jobs?cursor=&limit=
List jobs (paginated).

PATCH /api/v1/jobs/{id}
Update fields (e.g., options, schema, auth_profile_id).

DELETE /api/v1/jobs/{id}
Soft delete or deactivate.

Runs & Results
POST /api/v1/jobs/{id}/run
Trigger a run (async). Returns run id.

json
Copy
Edit
{ "run_id": "run_456", "status": "queued" }
GET /api/v1/runs/{id}
Run status and summary.

json
Copy
Edit
{
  "id":"run_456", "job_id":"job_123",
  "status":"running|success|error",
  "pages_fetched":3, "items_found":47,
  "credits_charged": 19.5
}
GET /api/v1/runs/{id}/results?cursor=&limit=
Paginated results.

json
Copy
Edit
{
  "data":[ { "name":"Widget A","price":12.99,"currency":"USD","url":"..." } ],
  "next_cursor": "..."
}
Exports
POST /api/v1/runs/{id}/exports
json
Copy
Edit
{ "format": "csv|xlsx|sheets" }
→ 202 Accepted { "export_id": "exp_1", "status":"processing" }

GET /api/v1/exports/{id}
Status or presigned URL:

json
Copy
Edit
{ "status":"ready", "download_url":"https://.../exp_1.csv?sig=..." }
Schedules
PUT /api/v1/jobs/{id}/schedule
json
Copy
Edit
{ "cron": "0 9 * * *", "tz": "America/New_York" }
DELETE /api/v1/jobs/{id}/schedule
Webhooks
POST /api/v1/webhooks
json
Copy
Edit
{ "url":"https://acme.com/hook", "secret":"***" }
Delivery payload example

json
Copy
Edit
{
  "event":"run.completed",
  "job_id":"job_123",
  "run_id":"run_456",
  "items_count":47,
  "results_url":"https://api.example.com/api/v1/runs/run_456/results"
}
Headers: X-Signature: sha256=...

Email (via main server)
Send notifications by POSTing to:
https://server.stream-lineai.com/email with signed payload:

json
Copy
Edit
{
  "to":"user@example.com",
  "template":"run_completed",
  "data":{ "job_id":"job_123","run_id":"run_456","items":47 },
  "hmac":"..."
}
Auth Profiles & Sessions
POST /api/v1/auth-profiles
json
Copy
Edit
{ "site_domain":"example.com","mode":"cookies|password|oauth|api_key","display_name":"Example Login" }
PUT /api/v1/auth-profiles/{id}/secrets
(Persist encrypted secrets; never returned.)

POST /api/v1/auth-profiles/{id}/login
Triggers login worker (Playwright). May require OTP.

POST /api/v1/auth-profiles/{id}/otp
Submit OTP for pending login.

GET /api/v1/auth-profiles
List profiles (metadata only).

DELETE /api/v1/auth-profiles/{id}
Disable profile and purge sessions.

Schemas (extraction)
Example Product v1 (JSON Schema):

json
Copy
Edit
{
  "type":"object",
  "required":["name","price","currency","url"],
  "properties":{
    "name":{"type":"string"},
    "price":{"type":"number"},
    "currency":{"type":"string"},
    "url":{"type":"string","format":"uri"},
    "description":{"type":"string"},
    "availability":{"type":"string"}
  }
}
Error model
json
Copy
Edit
{ "error": { "code":"STRING", "message":"Human-readable", "details":{} } }
