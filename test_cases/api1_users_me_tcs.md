# API 1 (Pool A — FR-04): PUT /api/users/me

- **Tổng số Test Cases:** `40` (AI sinh: `35`, Con người mở rộng: `5`)
- **Kết quả Audit (Human Review):** `VALID = 29`, `INVALID = 2`, `INCOMPLETE = 4`, `EXTENDED = 5`

| ID | Source | Category | Title | Auth | Expected HTTP | Audit Status | Audit Reasoning / Fix |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| `TC-API1-01` | AI | Domain | Valid full profile update | user | `200` | **VALID** | Covers standard valid 10-digit 0-prefix phone, name, and address. |
| `TC-API1-02` | AI | Domain | Valid 11-digit 0-prefix phone | user | `200` | **VALID** | Boundary upper length (11 digits) per FR-04 spec. |
| `TC-API1-03` | AI | Domain | Phone with 9 digits (below min) | user | `400` | **VALID** | Lower boundary violation for phone length. |
| `TC-API1-04` | AI | Domain | Phone with 12 digits (above max) | user | `400` | **VALID** | Upper boundary violation for phone length. |
| `TC-API1-05` | AI | Domain | Phone not starting with 0 | user | `400` | **VALID** | Format partition check per FR-04. |
| `TC-API1-06` | AI | Domain | Phone containing alphabetic chars | user | `400` | **VALID** | Invalid character type in phone. |
| `TC-API1-07` | AI | Domain | Phone with +84 prefix | user | `400` | **INCOMPLETE** | AI marked expected 200; corrected to 400 per strict FR-04 rule 'bat dau bang so 0, 10-11 chu so'. |
| `TC-API1-08` | AI | Domain | Empty name string | user | `400` | **VALID** | Required text field validation. |
| `TC-API1-09` | AI | Domain | Whitespace-only name | user | `400` | **VALID** | Boundary whitespace validation. |
| `TC-API1-10` | AI | Domain | Vietnamese Unicode characters in name and address | user | `200` | **VALID** | Localization / UTF-8 encoding check. |
| `TC-API1-11` | AI | Domain | Very long name (300 chars) | user | `400` | **INCOMPLETE** | AI had no length expectation; added 400 boundary expectation. |
| `TC-API1-12` | AI | Domain | Empty shipping_address | user | `400` | **VALID** | Empty required address check. |
| `TC-API1-13` | AI | Domain | Null values for all fields | user | `400` | **VALID** | Null type handling. |
| `TC-API1-14` | AI | Domain | Numeric type passed for name | user | `400` | **VALID** | Data type validation. |
| `TC-API1-15` | AI | Domain | Empty JSON body {} | user | `400` | **VALID** | Missing all fields. |
| `TC-API1-16` | AI | Domain | Partial update (only name provided) | user | `200` | **INVALID** | AI assumed partial PATCH semantics; PUT /api/users/me sets missing fields to NULL in SQLite. |
| `TC-API1-17` | AI | Domain | Attempt to change email field in body | user | `200` | **VALID** | Verifies email immutability via profile API. |
| `TC-API1-18` | AI | Domain | Special characters in address | user | `200` | **VALID** | Standard address punctuation. |
| `TC-API1-19` | AI | Domain | Phone with spaces or dashes | user | `400` | **VALID** | Strict digits-only check. |
| `TC-API1-20` | AI | Domain | Malformed JSON syntax | user | `400` | **VALID** | Malformed JSON handling. |
| `TC-API1-21` | AI | Security | Missing Authorization header (SEC-02) | none | `401` | **VALID** | SEC-02 authentication check. |
| `TC-API1-22` | AI | Security | Malformed Bearer token | invalid_jwt | `403` | **VALID** | JWT signature verification check. |
| `TC-API1-23` | AI | Security | SQL Injection in name field (SEC-05) | user | `200` | **VALID** | SEC-05 SQL injection resilience. |
| `TC-API1-24` | AI | Security | XSS script tag in name field (SEC-04) | user | `400` | **INCOMPLETE** | AI expected 200 blindly; noted SEC-04 sanitization requirement. |
| `TC-API1-25` | AI | Security | SQL Injection in shipping_address | user | `200` | **VALID** | SEC-05 check on address. |
| `TC-API1-26` | AI | Security | Role escalation attempt role='admin' (SEC-06) | user | `403` | **VALID** | Critical SEC-06 privilege escalation test. |
| `TC-API1-27` | AI | Security | Empty Bearer token after 'Bearer ' | empty_bearer | `401` | **VALID** | Empty token edge case. |
| `TC-API1-28` | AI | Security | Tampered JWT payload with admin role | invalid_jwt | `403` | **VALID** | JWT integrity check. |
| `TC-API1-29` | AI | Schema | Verify response JSON schema on 200 OK | user | `200` | **VALID** | Schema validation on success. |
| `TC-API1-30` | AI | Schema | Verify response Content-Type is application/json | user | `200` | **VALID** | Protocol header validation. |
| `TC-API1-31` | AI | Schema | Verify error JSON schema on 401 | none | `401` | **VALID** | Error schema validation. |
| `TC-API1-32` | AI | StateTransition | Persistence check: GET /api/users/me reflects updated fields | user | `200` | **VALID** | State persistence check. |
| `TC-API1-33` | AI | Domain | Extra unknown fields in JSON body | user | `200` | **VALID** | Mass assignment resilience. |
| `TC-API1-34` | AI | Domain | Wrong HTTP method GET on update payload | user | `200` | **INVALID** | AI confused GET /api/users/me as negative test for PUT; marked INVALID. |
| `TC-API1-35` | AI | Domain | Very long shipping_address (1000 chars) | user | `400` | **INCOMPLETE** | Added missing length boundary assertion. |
| `TC-API1-36` | Human-Extended | Security | Verify role escalation persistence: PUT role='admin' then access GET /api/admin/users | user | `403` | **EXTENDED** | AI only checked single request; missed verifying actual privilege escalation exploit chain. |
| `TC-API1-37` | Human-Extended | Security | Attempt role escalation with uppercase 'ADMIN' or 'superadmin' | user | `403` | **EXTENDED** | AI only tested exact 'admin' string. |
| `TC-API1-38` | Human-Extended | Security | Attempt IDOR via id field in body (id: 1 for admin) | user | `200` | **EXTENDED** | AI missed body IDOR injection test. |
| `TC-API1-39` | Human-Extended | Security | Verify GET /api/users/me does not leak password hash/plaintext (SEC-01) | user | `200` | **EXTENDED** | AI missed SEC-01 sensitive data exposure check on profile response. |
| `TC-API1-40` | Human-Extended | Domain | Update profile with empty string role='' | user | `200` | **EXTENDED** | AI missed falsy-check edge case on role parameter. |
