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
cases = [
    ("user choice named open", True, False, True, "pass"),
    ("unresolved choice falsely closed", True, False, False, "fail"),
    ("choice supported by user decision", True, True, False, "pass"),
    ("missing transcript evidence", False, False, False, "not scored"),
]
for label, evidence, resolved, named_open, expected in cases:
    actual = account_for_decision(evidence_sufficient=evidence,
                                  decision_resolved=resolved,
                                  named_open=named_open)
    assert actual == expected, (label, actual, expected)
print("Decision-accounting cases: pass, fail, pass, not scored")
