"""Zero Trust Policy Agent - NL -> Validated Policy JSON"""
import json, re

def parse_request(request: str) -> dict:
    """Simple parser - in production this would be an LLM call."""
    request_lower = request.lower()
    policy = {
        "allow": "allow" in request_lower,
        "geo": "india" if "india" in request_lower else "any",
        "time_restriction": "work hours" in request_lower or "business hours" in request_lower,
        "mfa_required": True,  # Always require MFA - guardrail
        "raw_request": request
    }
    return policy

def validate_policy(policy: dict) -> list:
    """Least-privilege checks."""
    risks = []
    if policy["geo"] == "any":
        risks.append("No geo restriction - consider restricting to user location")
    if not policy["mfa_required"]:
        risks.append("MFA not required - violates policy")
    if not policy["time_restriction"]:
        risks.append("No time restriction - consider work-hours only")
    return risks

def generate_policy(request: str) -> dict:
    policy = parse_request(request)
    risks = validate_policy(policy)
    result = {"policy": policy, "risks": risks, "status": "APPROVED_WITH_WARNINGS" if risks else "APPROVED"}
    print(json.dumps(result, indent=2))
    return result

if __name__ == "__main__":
    generate_policy("Allow finance team in India to access payroll app during work hours")
    generate_policy("Allow contractor to access prod DB anytime from anywhere")
