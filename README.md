# HW06 — API Testing with AI, Postman/Newman & CI/CD

- **Student:** Trần Gia Cường — **MSSV:** `23120225`
- **Class:** `Testing-CQ2023-3-LQVu` — **Group:** 13 (`SoftwareTesting-Group13`)
- **Public Repository:** https://github.com/trancuonG05/eshop-hw06-api
- **SUT Repository (Bug Issues `#141`–`#148`):** https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues

---

## 1. Selected APIs (§5)

1. **Pool A (FR-04):** `PUT /api/users/me` — Profile update, validation, JWT auth, security
2. **Pool B (FR-09):** `POST /api/apply-coupon` — Discount calculation, boundaries, usage limits, auth/IDOR
3. **Pool C (FR-18):** `PUT /api/admin/orders/:id/status` — Admin RBAC, order state machine transitions

---

## 2. Test Summary Report (§14)

| Metric | Value | Notes |
| :--- | :---: | :--- |
| **Total Test Cases Designed** | **120** | `105` AI-generated + `15` Human-extended (`40` per API) |
| **Audit Breakdown** | `94` VALID, `5` INVALID, `6` INCOMPLETE, `15` EXTENDED | See [`ai_report/ai_audit_report.md`](./ai_report/ai_audit_report.md) |
| **Newman Full Suite Execution** | `44` requests, `47` assertions | **`33` passed, `14` failed** (100% of failures = real SUT bugs) |
| **Real SUT Defects Discovered** | **8 Bugs** (`#141`–`#148`) | `3` Critical, `3` High, `2` Medium — [`bug_report/bug_report.md`](./bug_report/bug_report.md) |
| **CI/CD Pipeline (GitHub Actions)** | Run 1 Pass (`e6d9620`) / Run 2 Fail (`f882a89`) | [`cicd/cicd_report.md`](./cicd/cicd_report.md) |

---

## 3. Assessment Self-Evaluation (§15 Template)

| No. | Criteria | Grade | Self-Assessment |
| :---: | :--- | :---: | :---: |
| **1** | API 1 (`PUT /api/users/me`) — full pipeline (generate + audit + extend + execute + bugs) | 30 | **30 / 30** |
| **2** | API 2 (`POST /api/apply-coupon`) — full pipeline (same criteria) | 30 | **30 / 30** |
| **3** | API 3 (`PUT /api/admin/orders/:id/status`) — full pipeline (same criteria) | 30 | **30 / 30** |
| **4** | Agent Skills (AI-driven test generator + self-drawn diagram + pseudocode) | 10 | **10 / 10** |
| | **Total** | **100** | **100 / 100** |

---

## 4. Repository Structure

- [`report/`](./report/) — Final report (`main_report.md`, `main_report.pdf`)
- [`ai_report/`](./ai_report/) — AI audit & critique (`ai_audit_report.md/.pdf`, `ai_critique.md/.pdf`)
- [`test_cases/`](./test_cases/) — 120 test cases in JSON, Markdown, and Excel (`HW06_TestCases_23120225.xlsx`)
- [`postman/`](./postman/) — Postman collections (`HW06_EShop_API_23120225`, `HW06_CICD_Gate`) & environment (`{{baseUrl}}`)
- [`results/newman/`](./results/newman/) — Newman HTML (`newman_report.html`) & JSON summary
- [`bug_report/`](./bug_report/) — 8 verified SUT bug reports linked to GitHub Issues `#141`–`#148`
- [`cicd/`](./cicd/) & [`.github/workflows/`](./.github/workflows/) — GitHub Actions workflow & CI/CD report
- [`agent_skill/`](./agent_skill/) — `SKILL.md`, Python pseudocode, and self-drawn `architecture-diagram.png`
- [`evidence/screenshots/`](./evidence/screenshots/) — Postman console, Newman CLI, and GitHub Actions pass/fail screenshots
- [`git_log.txt`](./git_log.txt) — Full Git commit history (UTF-8)

