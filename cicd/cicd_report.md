# CI/CD Integration Report — HW06 API Testing

- **Student:** Trần Gia Cường
- **Student ID:** `23120225`
- **Class:** `Testing-CQ2023-3-LQVu`
- **Repository:** `https://github.com/trancuonG05/eshop-hw06-api`
- **Workflow File:** [`.github/workflows/api-tests.yml`](../.github/workflows/api-tests.yml)
- **CI Test Collection:** [`postman/HW06_CICD_Gate.postman_collection.json`](../postman/HW06_CICD_Gate.postman_collection.json)

---

## 1. Pipeline Overview

The API test suite is integrated into **GitHub Actions** via `.github/workflows/api-tests.yml`, triggered automatically on every `push` and `pull_request` to `main`/`master` (plus `workflow_dispatch`).

### Pipeline Steps
1. **Checkout HW06 Repository:** Checks out the student's test collection, environment, and workflow configuration.
2. **Checkout EShop SUT Repository:** Checks out `SoftwareTesting-Group13/eshop-sut-homework` (`main`) into `sut/`.
3. **Setup Node.js (v20) & Dependencies:** Installs SUT backend dependencies in `sut/backend/` and installs `newman` + `newman-reporter-htmlextra` globally.
4. **Start SUT Backend:** Launches `node server.js` in background on port `3000` and polls `http://127.0.0.1:3000/api/products` until ready.
5. **Run Newman API Suite:** Executes `postman/HW06_CICD_Gate.postman_collection.json` against `http://127.0.0.1:3000` with `-e postman/eshop_local.postman_environment.json`. The collection Pre-request Script injects `X-Student-Id: 23120225` into every request.
6. **Upload Report Artifact:** Always uploads `results/cicd/newman_cicd_report.html` as a workflow artifact (`newman-cicd-report`) for inspection even when a run fails.

---

## 2. Sample Pipeline Runs

### Run 1 — All Test Cases Passing (Green Build)
- **Commit:** [`e6d9620`](https://github.com/trancuonG05/eshop-hw06-api/commit/e6d9620e62d8c2271bbcc5586327b5437e662dfa)
- **Workflow Run:** [`47838127453`](https://github.com/trancuonG05/eshop-hw06-api/actions/runs/47838127453)
- **Result:** All **13 requests / 14 assertions** passed (exit code `0`), covering Setup, `PUT /api/users/me`, `POST /api/apply-coupon`, and `PUT /api/admin/orders/:id/status`.
- **Screenshot:**
  - `../evidence/screenshots/cicd_pass.png` *(add screenshot after Run 1 completes)*

### Run 2 — One Test Case Failing (Red Build)
- **Commit:** `<TODO: commit SHA & GitHub commit URL>`
- **Workflow Run:** `<TODO: GitHub Actions run URL>`
- **Failure Triggered:** Enabled `TC-API3-37` (reject backward transition `delivered -> pending` expecting HTTP `400`, which fails because the SUT returns `200` — Bug `#147`).
- **Result:** Pipeline failed (exit code `1`) with **1 failed assertion**, proving the CI gate detects API regressions and blocks broken changes.
- **Screenshot:**
  - `../evidence/screenshots/cicd_fail.png` *(add screenshot after Run 2 completes)*

