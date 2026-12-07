# AI Critique — Critical Reflection on AI-Assisted API Testing

- **Student:** Trần Gia Cường (`23120225`)

Integrating AI into the HW06 API testing workflow significantly accelerated test design and automation, but it also exposed clear limitations that required strict human oversight. On the positive side, AI rapidly transformed `api_specification.md` into 105 structured black-box test cases across three endpoints (`PUT /api/users/me`, `POST /api/apply-coupon`, and `PUT /api/admin/orders/:id/status`), systematically covering equivalence partitions, boundary values, and standard negative inputs. It also sped up writing Postman Chai assertions, collection pre-request scripts (`X-Student-Id: 23120225`), and the GitHub Actions Newman pipeline.

However, relying on unverified AI output introduces serious risks. During the audit phase, 5 AI-generated cases were `INVALID` due to hallucinated request assumptions outside the specification, and 6 cases were `INCOMPLETE` because they omitted stateful preconditions such as registering tokens or creating orders via `/api/checkout` before testing state transitions. More importantly, AI defaulted to surface-level validation and missed high-impact security and business logic flaws. Only after human domain extension (+15 edge cases) and live Newman execution did we uncover critical vulnerabilities such as mass-assignment privilege escalation (`BUG-API1-01`), plaintext password leakage (`BUG-API1-03`), IDOR on coupon usage limits (`BUG-API2-03`), missing admin role enforcement (`BUG-API3-01`), and invalid `canceled -> delivered` transitions (`BUG-API3-02`).

In conclusion, AI is a strong productivity multiplier for test scaffolding and regression automation, but human testers remain essential to verify specification alignment, design adversarial security scenarios, and confirm real defects.

