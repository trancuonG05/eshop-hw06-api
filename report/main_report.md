# HW06 — API Testing with AI & CI/CD Final Report

- **Student:** Trần Gia Cường (`23120225`)
- **Class:** `Testing-CQ2023-3-LQVu` — **Group:** 13 (`SoftwareTesting-Group13`)
- **Public HW06 Repository:** `https://github.com/trancuonG05/eshop-hw06-api`
- **SUT Issue Tracker:** `https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues`

---

## 1. Selected 3 APIs (§5)

| # | Pool | FR | Endpoint | Key Test Focus |
| :---: | :---: | :---: | :--- | :--- |
| 1 | Pool A | FR-04 | `PUT /api/users/me` | Profile update, Vietnamese phone format (`0...`, 10–11 digits), JWT auth, mass-assignment (`role`), password exposure |
| 2 | Pool B | FR-09 | `POST /api/apply-coupon` | Coupon discount calculation (`percent` vs `fixed`), `min_order_amount` boundary (`>=`), expiry, per-user usage limit, auth/IDOR |
| 3 | Pool C | FR-18 | `PUT /api/admin/orders/:id/status` | Admin RBAC, order state machine (`pending -> confirmed -> shipping -> delivered` / `canceled`), invalid/terminal transitions |

---

## 2. Test Case Generation, Audit & Extension (120 TCs)

Using a structured 5-stage AI + Human-in-the-Loop (HITL) pipeline:
- **AI Generated:** `105` candidate TCs (`35` per API) across Equivalence Partitioning, BVA, RBAC, State Transition, and Security.
- **Human Audit:** `94` `VALID`, `5` `INVALID` (hallucinations/spec mismatches), `6` `INCOMPLETE` (missing setup/assertions repaired before execution).
- **Human Domain Extension:** `+15` edge-case TCs (`+5` per API) targeting privilege escalation, response leakage, IDOR, and terminal state bypass.

Artifacts: [`test_cases/HW06_TestCases_23120225.xlsx`](../test_cases/HW06_TestCases_23120225.xlsx), [`api1_users_me_tcs.md`](../test_cases/api1_users_me_tcs.md), [`api2_apply_coupon_tcs.md`](../test_cases/api2_apply_coupon_tcs.md), [`api3_order_status_tcs.md`](../test_cases/api3_order_status_tcs.md).

---

## 3. Postman & Newman Execution + Defect Discovery

- **Collection:** [`postman/HW06_EShop_API_23120225.postman_collection.json`](../postman/HW06_EShop_API_23120225.postman_collection.json) (uses `{{baseUrl}}` and Collection Pre-request Script injecting `X-Student-Id: 23120225`).
- **Newman Run (`6.2.3`):** `44` requests, `47` assertions — **`33` passed, `14` failed** (all 14 failures correspond to **8 real SUT defects**, logged on GitHub):

| Bug ID | API | Severity | Summary | GitHub Issue |
| :--- | :--- | :---: | :--- | :---: |
| `BUG-API1-01` | `PUT /api/users/me` | Critical | Privilege escalation via `role: "admin"` | [#141](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/141) |
| `BUG-API1-02` | `PUT /api/users/me` | Medium | Missing server-side phone/name validation | [#147](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/147) |
| `BUG-API1-03` | `GET /api/users/me` | High | Plaintext `password` leaked in response | [#142](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/142) |
| `BUG-API2-01` | `POST /api/apply-coupon` | Critical | Wrong percentage formula `total_amount * (1 - discount_value)` | [#143](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/143) |
| `BUG-API2-02` | `POST /api/apply-coupon` | Medium | Strict `>` instead of `>=` on `min_order_amount` | [#148](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/148) |
| `BUG-API2-03` | `POST /api/apply-coupon` | High | Missing JWT middleware & IDOR via body `user_id` | [#144](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/144) |
| `BUG-API3-01` | `PUT /api/admin/orders/:id/status` | Critical | Missing `admin` role check | [#145](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/145) |
| `BUG-API3-02` | `PUT /api/admin/orders/:id/status` | High | Allows `canceled -> delivered` terminal transition | [#146](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/146) |

Full details: [`bug_report/bug_report.md`](../bug_report/bug_report.md) and [`results/newman/newman_report.html`](../results/newman/newman_report.html).

---

## 4. CI/CD Integration (GitHub Actions)

- **Workflow:** [`.github/workflows/api-tests.yml`](../.github/workflows/api-tests.yml) automatically checks out the SUT backend (`SoftwareTesting-Group13/eshop-sut-homework`), starts `server.js` on port `3000`, runs Newman on [`HW06_CICD_Gate.postman_collection.json`](../postman/HW06_CICD_Gate.postman_collection.json), and uploads `newman-cicd-report`.
- **Run 1 (Green Build — All Pass):** Commit [`e6d9620`](https://github.com/trancuonG05/eshop-hw06-api/commit/e6d9620e62d8c2271bbcc5586327b5437e662dfa) -> Run [`47838127453`](https://github.com/trancuonG05/eshop-hw06-api/actions/runs/47838127453) (`Success`, 13 requests / 14 assertions passed).
- **Run 2 (Red Build — 1 Fail):** Commit [`f882a89`](https://github.com/trancuonG05/eshop-hw06-api/commit/f882a897ace66eb8f05c28dbd17564ae0b98f8d4) -> Run [`47838568684`](https://github.com/trancuonG05/eshop-hw06-api/actions/runs/47838568684) (`Failure`, `TC-API3-37` failed as expected due to Bug `#146`).

---

## 5. Agent Skill (AI-Driven API Test Generator)

- **Skill Specification:** [`agent_skill/SKILL.md`](../agent_skill/SKILL.md)
- **Pseudocode:** [`agent_skill/api_test_generator_pseudocode.py`](../agent_skill/api_test_generator_pseudocode.py)
- **Self-Drawn Architecture Diagram:** [`agent_skill/architecture-diagram.png`](../agent_skill/architecture-diagram.png)

