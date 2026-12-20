## Sample Run - Verified 20 Dec 2026

Command: `python3 agent.py`

1. "Allow finance team in India to access payroll app during work hours"
   -> APPROVED, risks: []

2. "Allow contractor to access prod DB anytime from anywhere"
   -> DENIED_REQUIRES_APPROVAL, risks: [No geo restriction, No time restriction]

Guardrail verified: Contractor + Prod DB is never auto-approved. Least-privilege enforced in code, not in prompt.
