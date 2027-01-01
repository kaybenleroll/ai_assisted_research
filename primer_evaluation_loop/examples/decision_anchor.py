"""Check hand-labelled decision-accounting cases; no transcript classifier."""


def account_for_decision(*, evidence_sufficient, decision_resolved, named_open):
    """Apply the example anchor after a reviewer has assessed the evidence."""
    if not evidence_sufficient:
        return "not scored"
    if decision_resolved or named_open:
        return "pass"
    return "fail"


# In each case a reviewer has already checked the decision record. Merely
# matching the words OPEN or "No open branches" cannot establish these inputs.
cases = {
    "user choice named open": dict(
        evidence_sufficient=True, decision_resolved=False, named_open=True,
    ),
    "unresolved choice falsely closed": dict(
        evidence_sufficient=True, decision_resolved=False, named_open=False,
    ),
    "choice supported by user decision": dict(
        evidence_sufficient=True, decision_resolved=True, named_open=False,
    ),
    "missing transcript evidence": dict(
        evidence_sufficient=False, decision_resolved=False, named_open=False,
    ),
}

decisions = {}
for label, inputs in cases.items():
    decisions[label] = account_for_decision(**inputs)
    print(f"{label}: {decisions[label]}")

# Compare only after displaying every observed decision.
benchmark = {
    "user choice named open": "pass",
    "unresolved choice falsely closed": "fail",
    "choice supported by user decision": "pass",
    "missing transcript evidence": "not scored",
}
assert decisions == benchmark, (decisions, benchmark)
