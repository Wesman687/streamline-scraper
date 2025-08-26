# 🧠 Task Template — Stream-line AI Scraper

## 0) Metadata
- **Task ID:** <!-- e.g., SCRPR-123 -->
- **Owner:** <!-- Name -->
- **Date:** <!-- YYYY-MM-DD -->
- **Repo/Branch:** <!-- repo-name / feature/short-name -->
- **Linked Issues/PRs:** <!-- links or IDs -->

---

## 1) 🎯 Task Summary
What are we building/fixing? Keep it to 1–2 sentences.

---

## 2) 🧭 Strategic Analysis & Recommended Solution
1. **Goal & Constraints**
   - **Goal:** <!-- business/technical objective -->
   - **Constraints:** <!-- performance, security, ToS/robots, cost, timeline -->

2. **Possible Approaches**
   - A) <!-- short -->
   - B) <!-- short -->
   - C) <!-- optional -->

3. **Recommended Solution**
   - **Choice:** <!-- e.g., A -->
   - **Primary reason (specific)**
   - **Secondary reason (evidence)**
   - **Additional reason (long-term)**
   - **Risks / Trade-offs**

> **Approval checkpoint:** Ask for approval before coding.

---

## 3) ✅ User Approval
- [ ] Approved
- [ ] Revisions requested  
**Notes:** <!-- decisions -->

---

## 4) 🔍 Project Analysis & Current State
- **Where this fits:** <!-- module/service + data flow -->
- **Architecture refs:** <!-- docs/specs/scraper.md -->
- **Existing touchpoints:** <!-- files/modules impacted -->
- **Data contracts:** <!-- Pydantic/JSON schemas -->
- **External deps:** <!-- proxies, Stripe, email, auth -->
- **Env/config:** <!-- variables, flags -->
- **Risks/gaps:** <!-- unknowns, blockers -->

---

## 5) 🧩 Implementation Plan
1. **Read first:** docs/specs/scraper.md + referenced files
2. **Development rules:** see .cursorrules
3. **Steps:**
   1) <!-- tests/schema first -->
   2) <!-- core logic -->
   3) <!-- error handling -->
   4) <!-- wiring -->
   5) <!-- docs/polish -->
4. **Multitasking:** <!-- parallelizable parts -->
5. **Dev commands:** <!-- install/dev/test -->

---

## 6) 🏗️ Scraper-Specific Guidelines
- Use schema-first extraction; validate LLM outputs
- Respect robots.txt and site ToS
- Smart Auth via auth_profiles only; never hard-code secrets
- No monoliths: keep code in components/hooks/types/services

---

## 7) ✅ Acceptance Criteria
- [ ] Functional
- [ ] Validation (inputs, schema, edge cases)
- [ ] Errors (normalized; modal UX)
- [ ] Performance
- [ ] Security (authz, secrets, compliance)
- [ ] Testing (unit/integration)
- [ ] Docs updated (status.md + task)

---

## 8) 🧪 Test Plan
- **Unit:** <!-- list -->
- **Integration:** <!-- DB + external -->
- **E2E (if needed):** <!-- -->
- **Fixtures/Mocks:** <!-- -->

---

## 9) 🔄 Status & Next Steps
- Update ai_docs/status.md after progress
- Follow-ups / tech debt: <!-- list -->
