# API 3 (Pool C — FR-18): PUT /api/admin/orders/:id/status

- **Tổng số Test Cases:** `40` (AI sinh: `35`, Con người mở rộng: `5`)
- **Kết quả Audit (Human Review):** `VALID = 34`, `INVALID = 0`, `INCOMPLETE = 1`, `EXTENDED = 5`

| ID | Source | Category | Title | Auth | Expected HTTP | Audit Status | Audit Reasoning / Fix |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| `TC-API3-01` | AI | StateTransition | Valid: pending -> confirmed | admin | `200` | **VALID** | Valid forward transition per FR-10. |
| `TC-API3-02` | AI | StateTransition | Valid: confirmed -> shipping | admin | `200` | **VALID** | Valid forward transition per FR-10. |
| `TC-API3-03` | AI | StateTransition | Valid: shipping -> delivered | admin | `200` | **VALID** | Valid forward transition per FR-10. |
| `TC-API3-04` | AI | StateTransition | Valid: pending -> canceled | admin | `200` | **VALID** | Valid cancellation from pending per FR-10. |
| `TC-API3-05` | AI | StateTransition | Valid: confirmed -> canceled | admin | `200` | **VALID** | Valid cancellation from confirmed per FR-10. |
| `TC-API3-06` | AI | StateTransition | Invalid: pending -> shipping (skip confirmed) | admin | `400` | **VALID** | Prevents skipping confirmed. |
| `TC-API3-07` | AI | StateTransition | Invalid: pending -> delivered (skip all) | admin | `400` | **VALID** | Prevents jumping straight to delivered. |
| `TC-API3-08` | AI | StateTransition | Invalid: confirmed -> pending (backward) | admin | `400` | **VALID** | Prevents backward transition. |
| `TC-API3-09` | AI | StateTransition | Invalid: confirmed -> delivered (skip shipping) | admin | `400` | **VALID** | Prevents skipping shipping. |
| `TC-API3-10` | AI | StateTransition | Invalid: shipping -> pending (backward) | admin | `400` | **VALID** | Prevents backward transition. |
| `TC-API3-11` | AI | StateTransition | Invalid: shipping -> confirmed (backward) | admin | `400` | **VALID** | Prevents backward transition. |
| `TC-API3-12` | AI | StateTransition | Invalid: shipping -> canceled | admin | `400` | **VALID** | Enforces shipping cancel lock per FR-10. |
| `TC-API3-13` | AI | StateTransition | Invalid: delivered -> pending (final state) | admin | `400` | **VALID** | Delivered is terminal state. |
| `TC-API3-14` | AI | StateTransition | Invalid: delivered -> canceled (final state) | admin | `400` | **VALID** | Delivered cannot be canceled. |
| `TC-API3-15` | AI | StateTransition | Invalid: canceled -> pending (final state) | admin | `400` | **VALID** | Canceled is terminal state. |
| `TC-API3-16` | AI | StateTransition | Invalid: canceled -> confirmed (final state) | admin | `400` | **VALID** | Canceled cannot be reopened. |
| `TC-API3-17` | AI | StateTransition | Invalid: canceled -> shipping (final state) | admin | `400` | **VALID** | Canceled cannot be shipped. |
| `TC-API3-18` | AI | StateTransition | Self-transition: pending -> pending | admin | `400` | **VALID** | Idempotency / no-op guard. |
| `TC-API3-19` | AI | StateTransition | Self-transition: delivered -> delivered | admin | `400` | **VALID** | Terminal state guard. |
| `TC-API3-20` | AI | Domain | Unknown status value ('refunded') | admin | `400` | **VALID** | Enum domain validation. |
| `TC-API3-21` | AI | Domain | Empty status string '' | admin | `400` | **VALID** | Required field validation. |
| `TC-API3-22` | AI | Domain | Null status value | admin | `400` | **VALID** | Null validation. |
| `TC-API3-23` | AI | Domain | Uppercase status ('CONFIRMED') | admin | `400` | **VALID** | Case sensitivity check. |
| `TC-API3-24` | AI | Domain | Non-existent order ID (999999) | admin | `404` | **VALID** | Missing resource check. |
| `TC-API3-25` | AI | Domain | Non-numeric order ID ('abc') | admin | `404` | **VALID** | Invalid path parameter type. |
| `TC-API3-26` | AI | Domain | Negative order ID (-1) | admin | `404` | **VALID** | Negative ID boundary. |
| `TC-API3-27` | AI | Domain | Empty JSON body {} | admin | `400` | **VALID** | Missing status key. |
| `TC-API3-28` | AI | Domain | Malformed JSON body | admin | `400` | **VALID** | JSON parser check. |
| `TC-API3-29` | AI | Security | No Authorization header (SEC-02) | none | `401` | **VALID** | SEC-02 missing token. |
| `TC-API3-30` | AI | Security | Invalid JWT token | invalid_jwt | `403` | **VALID** | JWT verification check. |
| `TC-API3-31` | AI | Security | SQL Injection in order ID path parameter | admin | `404` | **VALID** | SEC-05 SQLi on path param. |
| `TC-API3-32` | AI | Security | SQL Injection in status body | admin | `400` | **VALID** | SEC-05 SQLi in body. |
| `TC-API3-33` | AI | Schema | Verify 200 OK JSON schema ('message') | admin | `200` | **VALID** | Success response schema. |
| `TC-API3-34` | AI | Schema | Verify 400 error JSON schema ('error') | admin | `400` | **VALID** | Error response schema. |
| `TC-API3-35` | AI | StateTransition | Full happy path chain pending -> confirmed -> shipping -> delivered | admin | `200` | **INCOMPLETE** | AI listed as 1 request instead of 3 chained sequential transitions. |
| `TC-API3-36` | Human-Extended | Security | Regular user (role='user') attempts admin status update (SEC-03) | user | `403` | **EXTENDED** | AI only tested missing/invalid JWT and completely missed RBAC role='user' check (SEC-03)! |
| `TC-API3-37` | Human-Extended | StateTransition | Invalid final-state transition: canceled -> delivered (FR-10) | admin | `400` | **EXTENDED** | AI missed testing canceled -> delivered specifically, which is a real bug in server.js:550! |
| `TC-API3-38` | Human-Extended | StateTransition | Self-transition: confirmed -> confirmed and shipping -> shipping | admin | `400` | **EXTENDED** | AI only tested pending/delivered self-transitions. |
| `TC-API3-39` | Human-Extended | Security | Regular user attempts to mark their own pending order as delivered | user | `403` | **EXTENDED** | Combined RBAC + state transition security test. |
| `TC-API3-40` | Human-Extended | Domain | Extra fields in body (e.g. total_amount: 0) alongside valid status | admin | `200` | **EXTENDED** | Mass assignment protection check on order. |
