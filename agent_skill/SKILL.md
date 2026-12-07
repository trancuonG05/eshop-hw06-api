---
name: eshop-api-test-generator
description: AI-driven black-box API test generator, auditor, and Postman/Newman exporter for RESTful endpoints specified in api_specification.md.
---

# EShop AI-Driven API Test Generator Skill

- **Author:** Trần Gia Cường (`23120225`)
- **Course:** CSC13003 — Software Testing (`Testing-CQ2023-3-LQVu`)
- **Architecture Diagram:** [`architecture-diagram.png`](./architecture-diagram.png) *(self-drawn diagram)*
- **Pseudocode Implementation:** [`api_test_generator_pseudocode.py`](./api_test_generator_pseudocode.py)

---

## 1. Purpose
Automate the generation, auditing, and executable packaging of comprehensive black-box REST API test suites directly from a Markdown API specification (`api_specification.md`), while enforcing a mandatory **Human-in-the-Loop (HITL)** audit and extension gate to eliminate AI hallucinations.

---

## 2. Inputs & Outputs

| Direction | Artifact | Description |
| :--- | :--- | :--- |
| **Input 1** | `api_specification.md` | Endpoint paths, HTTP methods, auth/role rules, request schemas, business rules, and expected status codes |
| **Input 2** | `student_id` & `baseUrl` | Student identifier (`23120225`) for request tracing and parameterized environment URL (`{{baseUrl}}`) |
| **Output 1** | `test_cases/*.json`, `*.md`, `*.xlsx` | Audited & extended test case matrices (`VALID` / `INVALID` / `INCOMPLETE`) |
| **Output 2** | `postman/*.postman_collection.json` | Executable Postman v2.1 collection with Pre-request Script (`X-Student-Id`) and Chai assertions |
| **Output 3** | `.github/workflows/api-tests.yml` | Automated Newman CI/CD regression gate |

---

## 3. Pipeline Stages

### Stage 1 — Specification Parser
- Reads `api_specification.md` and extracts structured `EndpointSpec` objects:
  - `method`, `path`, `auth_required` (`JWT`), `required_role` (`user` / `admin`)
  - `request_fields` (types, constraints, required/optional)
  - `business_rules` (e.g., coupon `min_order_amount`, `max_uses_per_user`, order state machine transitions)

### Stage 2 — Systematic Black-Box Test Generator
Generates at least **35 candidate test cases per endpoint** across 7 test design techniques:
1. **Equivalence Partitioning & Happy Path:** Valid payloads and boundary-valid values.
2. **Authentication & Authorization (RBAC):** Missing token (`401`), expired/malformed JWT (`401`/`403`), privilege escalation (`user` calling `admin` endpoint -> `403`).
3. **Input Validation & Boundary Value Analysis (BVA):** `min - 1`, `min`, `max + 1`, empty/null, wrong types, SQL/XSS payloads.
4. **Business Rule Verification:** Coupon expiry, minimum order thresholds, per-user usage limits.
5. **State Transition Testing:** Valid transitions (`pending -> confirmed -> shipping -> delivered`) vs. forbidden transitions (`delivered -> pending`, `canceled -> delivered`).
6. **Negative & Error Handling:** Non-existent resource IDs (`404`), malformed JSON (`400`).
7. **Concurrency / Idempotency:** Repeated submissions and race-condition checks.

### Stage 3 — AI Self-Audit & Human Classification Gate
Every generated test case is audited against `api_specification.md` and tagged:
- `VALID`: Preconditions, inputs, and expected status/body match the specification.
- `INVALID`: Contradicts the specification or relies on hallucinated fields/endpoints -> **dropped or rewritten**.
- `INCOMPLETE`: Missing setup steps (e.g., order creation before status transition) or missing assertions -> **repaired before execution**.

### Stage 4 — Human Domain Extension (+5 TCs/API)
The tester manually adds **5 high-risk edge cases per endpoint** that LLM generators commonly miss (e.g., mass-assignment of `role: "admin"` on profile update, negative `total_amount` bypass, terminal-state re-activation).

### Stage 5 — Executable Collection & CI/CD Export
- Compiles all approved test cases into a **Postman v2.1** collection:
  - Uses `{{baseUrl}}` (never hardcodes `localhost` or raw IPs).
  - Injects Collection-level Pre-request Script:
    ```javascript
    pm.request.headers.upsert({ key: 'X-Student-Id', value: pm.environment.get('student_id') || '23120225' });
    console.log('[Pre-request] X-Student-Id:', sid, '|', pm.info.requestName);
    ```
  - Runs via **Newman** locally and in **GitHub Actions** (`api-tests.yml`).

---

## 4. Guardrails
- **Zero Hardcoded Hosts:** All URLs must use `{{baseUrl}}`.
- **No Spec Guessing:** Every expected status code and payload key must trace back to `api_specification.md` or be flagged during Audit.
- **Fail-Fast CI Gate:** Any assertion failure exits Newman with non-zero status (`1`) and uploads `newman_cicd_report.html` for triage.

