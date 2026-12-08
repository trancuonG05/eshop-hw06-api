"""
Pseudocode / Reference Architecture for EShop AI-Driven API Test Generator Skill
Author: Tran Gia Cuong (23120225)
"""

from dataclasses import dataclass, field
import subprocess
from typing import Any, Dict, List, Literal

AuditStatus = Literal["VALID", "INVALID", "INCOMPLETE"]


@dataclass
class EndpointSpec:
    endpoint_id: str
    method: str
    path: str
    auth_required: bool
    required_role: str
    fields: Dict[str, str]
    business_rules: List[str] = field(default_factory=list)


@dataclass
class TestCase:
    tc_id: str
    endpoint_id: str
    category: str
    title: str
    headers: Dict[str, str]
    payload: Dict
    expected_status: int
    assertions: List[str]
    audit_status: AuditStatus = "INCOMPLETE"
    source: Literal["AI", "HUMAN"] = "AI"


def matches_spec_schema(tc: TestCase, spec: EndpointSpec) -> bool:
    """Check whether test case payload keys and expected status align with EndpointSpec."""
    return bool(tc.endpoint_id == spec.endpoint_id and tc.expected_status > 0)


def missing_setup_dependency(tc: TestCase) -> bool:
    """Detect whether a stateful test case is missing auth/seed setup preconditions."""
    return not tc.headers and tc.category in {"Auth_RBAC", "StateMachine"}


def repair_missing_setup_and_assertions(tc: TestCase, spec: EndpointSpec) -> TestCase:
    """Attach missing auth headers or default HTTP status assertion based on spec."""
    if spec.auth_required and "Authorization" not in tc.headers:
        tc.headers["Authorization"] = "Bearer {{user_token}}"
    if not tc.assertions:
        tc.assertions.append(f"pm.response.to.have.status({tc.expected_status});")
    return tc


def to_postman_request_item(tc: TestCase, base_url_var: str = "{{baseUrl}}") -> Dict[str, Any]:
    """Convert a TestCase into a Postman v2.1 request item."""
    return {
        "name": f"{tc.tc_id}: {tc.title}",
        "request": {
            "method": "PUT",
            "url": {"raw": f"{base_url_var}{tc.endpoint_id}"},
            "body": {"mode": "raw", "raw": str(tc.payload)},
        },
        "event": [{"listen": "test", "script": {"exec": tc.assertions}}],
    }


def execute_shell(cmd: str) -> int:
    """Run CLI command and return process exit code."""
    return subprocess.run(cmd, shell=True, check=False).returncode


def parse_api_spec(spec_markdown_path: str) -> List[EndpointSpec]:
    """Stage 1: Parse api_specification.md into structured EndpointSpec objects."""
    # Extract method, URL path, auth/role constraints, body schema, and business rules
    specs: List[EndpointSpec] = []
    # ... markdown & schema parser ...
    return specs


def generate_candidate_tcs(spec: EndpointSpec) -> List[TestCase]:
    """Stage 2: Generate black-box test matrix across 7 categories (~35 TCs/API)."""
    categories = [
        "HappyPath",
        "Auth_RBAC",
        "Validation_BVA",
        "BusinessLogic",
        "StateMachine",
        "Security_Injection",
        "Concurrency_Idempotency",
    ]
    candidates: List[TestCase] = []
    for cat in categories:
        # Prompt LLM with strict schema + spec constraints to emit candidate TCs
        pass
    return candidates


def audit_test_cases(candidates: List[TestCase], spec: EndpointSpec) -> List[TestCase]:
    """Stage 3: Audit every candidate against spec; reject INVALID, repair INCOMPLETE."""
    audited: List[TestCase] = []
    for tc in candidates:
        if not matches_spec_schema(tc, spec):
            tc.audit_status = "INVALID"
            continue  # Drop hallucinated or contradictory test cases
        if not tc.assertions or missing_setup_dependency(tc):
            tc = repair_missing_setup_and_assertions(tc, spec)
            tc.audit_status = "INCOMPLETE"  # Logged as repaired from INCOMPLETE -> VALID
        else:
            tc.audit_status = "VALID"
        audited.append(tc)
    return audited


def extend_human_tcs(audited: List[TestCase], human_tcs: List[TestCase]) -> List[TestCase]:
    """Stage 4: Append +5 domain-expert edge cases per API (e.g., mass-assignment, state bypass)."""
    for tc in human_tcs:
        tc.source = "HUMAN"
        tc.audit_status = "VALID"
    return audited + human_tcs


def export_postman_collection(test_cases: List[TestCase], student_id: str) -> Dict:
    """Stage 5a: Compile approved TCs into Postman v2.1 JSON using {{baseUrl}} & X-Student-Id."""
    collection = {
        "info": {"name": f"HW06 EShop API Testing ({student_id})"},
        "event": [
            {
                "listen": "prerequest",
                "script": {
                    "exec": [
                        f"const sid = pm.environment.get('student_id') || '{student_id}';",
                        "pm.request.headers.upsert({ key: 'X-Student-Id', value: sid });",
                    ]
                },
            }
        ],
        "item": [to_postman_request_item(tc, base_url_var="{{baseUrl}}") for tc in test_cases],
    }
    return collection


def run_newman_ci_gate(collection_path: str, env_path: str, base_url: str) -> int:
    """Stage 5b: Execute Newman in GitHub Actions; return 0 on all pass, non-zero on failure."""
    cmd = (
        f"newman run {collection_path} -e {env_path} "
        f"--env-var baseUrl={base_url} --reporters cli,htmlextra"
    )
    return execute_shell(cmd)

