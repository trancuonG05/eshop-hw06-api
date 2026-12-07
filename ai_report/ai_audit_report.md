# AI Audit Report — HW06 API Testing

- **Student:** Trần Gia Cường (`23120225`)
- **Scope:** Audit of `105` AI-generated test cases and `+15` human-extended test cases across 3 EShop REST APIs (`120` TCs total).

---

## 1. Quantitative Audit Summary

| API Endpoint | AI Generated | `VALID` | `INVALID` | `INCOMPLETE` | `EXTENDED` (Human) | Final Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **API 1:** `PUT /api/users/me` | 35 | 29 | 2 | 4 | 5 | **40** |
| **API 2:** `POST /api/apply-coupon` | 35 | 31 | 3 | 1 | 5 | **40** |
| **API 3:** `PUT /api/admin/orders/:id/status` | 35 | 34 | 0 | 1 | 5 | **40** |
| **Total** | **105** | **94 (89.5%)** | **5 (4.8%)** | **6 (5.7%)** | **15** | **120** |

---

## 2. Analysis of AI Weaknesses Caught During Audit

1. **Hallucinated Spec Assumptions (`INVALID` — 5 TCs):**
   - On `PUT /api/users/me` and `POST /api/apply-coupon`, AI occasionally assumed fields, error formats, or coupon codes not defined in `api_specification.md` (e.g., assuming email update via `/api/users/me` or non-existent coupon discount tiers). These were flagged `INVALID` so test failures reflect true SUT bugs rather than bad expectations.
2. **Missing Preconditions & Setup Chains (`INCOMPLETE` — 6 TCs):**
   - AI generated stateless single-request cases for `PUT /api/admin/orders/:id/status` and `PUT /api/users/me` without chaining `POST /api/login` or `POST /api/checkout` to dynamically capture `user_token`, `admin_token`, and `orderId`. During audit/export, these were repaired with `00_Setup_Auth_And_Seed` environment variables.
3. **Blind Spots Requiring Human Extension (`+15` TCs):**
   - AI focused heavily on happy paths and basic null/type validation, missing deeper security & business-logic flaws. Human-extended TCs directly uncovered:
     - **Privilege escalation (`TC-API1-36` -> Bug `#141`):** Sending `role: "admin"` in `PUT /api/users/me`.
     - **Sensitive data exposure (`TC-API1-39` -> Bug `#142`):** Plaintext `password` returned in `GET /api/users/me`.
     - **IDOR & missing auth (`TC-API2-37` -> Bug `#144`):** Spoofing `user_id` in `POST /api/apply-coupon` without JWT.
     - **RBAC bypass & terminal state violation (`TC-API3-36`, `TC-API3-37` -> Bugs `#145`, `#146`).**

