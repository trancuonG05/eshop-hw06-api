# API 2 (Pool B — FR-09): POST /api/apply-coupon

- **Tổng số Test Cases:** `40` (AI sinh: `35`, Con người mở rộng: `5`)
- **Kết quả Audit (Human Review):** `VALID = 31`, `INVALID = 3`, `INCOMPLETE = 1`, `EXTENDED = 5`

| ID | Source | Category | Title | Auth | Expected HTTP | Audit Status | Audit Reasoning / Fix |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| `TC-API2-01` | AI | Domain | Valid percent coupon SAVE10 above min_order_amount | user | `200` | **VALID** | Tests standard percent calculation formula. |
| `TC-API2-02` | AI | Domain | Valid fixed coupon BIGBUY above min_order_amount | user | `200` | **VALID** | Tests fixed discount calculation. |
| `TC-API2-03` | AI | Domain | Boundary: total_amount EQUALS min_order_amount (C3 >=) | user | `200` | **INVALID** | AI originally expected 400 matching buggy code '>'; corrected to 200 per spec C3 '>='. |
| `TC-API2-04` | AI | Domain | Below min_order_amount by 1 VND (299999) | user | `400` | **VALID** | Exact lower boundary just below threshold. |
| `TC-API2-05` | AI | Domain | Above min_order_amount by 1 VND (300001) | user | `200` | **VALID** | Exact boundary just above threshold. |
| `TC-API2-06` | AI | Domain | Non-existent coupon code (C1) | user | `404` | **VALID** | C1 existence validation. |
| `TC-API2-07` | AI | Domain | Empty coupon code | user | `400` | **VALID** | Missing required field. |
| `TC-API2-08` | AI | Domain | Null coupon code | user | `400` | **VALID** | Null handling. |
| `TC-API2-09` | AI | Domain | Expired coupon EXPIRED (C2) | user | `400` | **VALID** | C2 expiration date check. |
| `TC-API2-10` | AI | Domain | Case sensitivity on coupon code ('save10') | user | `404` | **VALID** | Case sensitivity behavior check. |
| `TC-API2-11` | AI | Domain | Negative total_amount (-100000) | user | `400` | **VALID** | Invalid negative domain. |
| `TC-API2-12` | AI | Domain | Zero total_amount (0) | user | `400` | **VALID** | Boundary zero. |
| `TC-API2-13` | AI | Domain | String type for total_amount ('500000abc') | user | `400` | **VALID** | Type validation. |
| `TC-API2-14` | AI | Domain | Fixed coupon VIP100 (100k off, max 2 uses) | user | `200` | **VALID** | Multi-use fixed coupon check. |
| `TC-API2-15` | AI | Domain | Fixed discount greater than total_amount | user | `200` | **INCOMPLETE** | AI missed checking final_amount >= 0 invariant. |
| `TC-API2-16` | AI | Domain | Whitespace around coupon code (' SAVE10 ') | user | `404` | **VALID** | Whitespace sensitivity. |
| `TC-API2-17` | AI | Domain | Missing total_amount field | user | `400` | **VALID** | Missing required parameter. |
| `TC-API2-18` | AI | Domain | Very large total_amount (1,000,000,000) | user | `200` | **VALID** | Upper numeric boundary. |
| `TC-API2-19` | AI | Domain | Decimal total_amount (500000.50) | user | `200` | **VALID** | Floating point handling. |
| `TC-API2-20` | AI | Domain | Empty JSON body {} | user | `400` | **VALID** | Empty request payload. |
| `TC-API2-21` | AI | StateTransition | Usage limit C5: user already used SAVE10 once (max=1) | user | `400` | **VALID** | C5 max_uses_per_user enforcement. |
| `TC-API2-22` | AI | StateTransition | Usage limit C5: user used VIP100 once (max=2) -> allowed | user | `200` | **VALID** | Boundary below max_uses_per_user. |
| `TC-API2-23` | AI | Security | Unauthenticated call without JWT (C4 / SEC-02) | none | `401` | **VALID** | Critical C4/SEC-02 authentication check. |
| `TC-API2-24` | AI | Security | SQL Injection in coupon code | user | `404` | **VALID** | SEC-05 SQL injection check. |
| `TC-API2-25` | AI | Security | SQL Injection in user_id field | user | `200` | **VALID** | SEC-05 SQLi on numeric ID. |
| `TC-API2-26` | AI | Security | Invalid JWT token | invalid_jwt | `403` | **VALID** | JWT validation check. |
| `TC-API2-27` | AI | Security | XSS payload in coupon code | user | `404` | **VALID** | Input sanitization. |
| `TC-API2-28` | AI | Schema | Verify success JSON schema (success, coupon_id, discount_amount, final_amount, message) | user | `200` | **VALID** | Schema validation per spec. |
| `TC-API2-29` | AI | Schema | Verify error JSON schema on 404 | user | `404` | **VALID** | Error schema validation. |
| `TC-API2-30` | AI | Schema | Verify error JSON schema on 400 | user | `400` | **VALID** | Error schema validation. |
| `TC-API2-31` | AI | Domain | Verify BIGBUY at exact min_order_amount = 500000 | user | `200` | **INVALID** | AI copied '>' bug into expectation; corrected to 200 per spec C3. |
| `TC-API2-32` | AI | Domain | Verify VIP100 at exact min_order_amount = 300000 | user | `200` | **INVALID** | Corrected to 200 per spec C3. |
| `TC-API2-33` | AI | Domain | Malformed JSON body | user | `400` | **VALID** | Parser error check. |
| `TC-API2-34` | AI | Domain | Boolean passed as coupon code | user | `404` | **VALID** | Type check. |
| `TC-API2-35` | AI | Domain | Array passed as total_amount | user | `400` | **VALID** | Type check. |
| `TC-API2-36` | Human-Extended | Security | IDOR: User 2 passes user_id=999 in body to bypass usage limit | user | `403` | **EXTENDED** | AI missed IDOR vulnerability where trusting body.user_id bypasses C5 limit. |
| `TC-API2-37` | Human-Extended | Security | Omit user_id in body completely to bypass C5 usage check | user | `401` | **EXTENDED** | AI always included user_id in payload and missed the 'else' branch skipping C5. |
| `TC-API2-38` | Human-Extended | Domain | Verify percent formula invariant: 0 < discount_amount <= total_amount | user | `200` | **EXTENDED** | AI only checked HTTP 200 without asserting discount_amount > 0 & final_amount < total_amount. |
| `TC-API2-39` | Human-Extended | StateTransition | Coupon deactivated (is_active = 0) must be rejected | user | `404` | **EXTENDED** | AI only tested non-existent code, missed inactive coupon state. |
| `TC-API2-40` | Human-Extended | Domain | Negative discount_value or division edge case check | user | `200` | **EXTENDED** | Odd-number rounding check for percent calculation. |
