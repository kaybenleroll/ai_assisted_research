"""Deterministic approval and resume demonstration; not a production service."""

from copy import deepcopy


MAX_REFUND_DOLLARS = 50


def same_action(left, right):
    # Python otherwise treats 1, 1.0 and True as equal dollar amounts.
    return (left is not None and right is not None
            and type(left["amount"]) is type(right["amount"])
            and left == right)


class NotDispatched(Exception):
    """The fake transport knows the request was not sent."""


class OutcomeUnknown(Exception):
    """The fake transport lost the response after dispatch."""


class FakeRefundService:
    def __init__(self):
        self.operations = {}
        self.calls = 0

    def refund(self, operation_id, action, failure=None):
        self.calls += 1
        if failure == "before":
            raise NotDispatched()
        if operation_id in self.operations:
            if not same_action(self.operations[operation_id], action):
                raise ValueError("operation ID reused for different action")
        else:
            self.operations[operation_id] = deepcopy(action)
        if failure == "after":
            raise OutcomeUnknown()
        return "refunded"

    def lookup(self, operation_id):
        return deepcopy(self.operations.get(operation_id))


def propose(operation_id, order_id, amount):
    return {
        "operation_id": operation_id,
        "action": {"order_id": order_id, "amount": amount},
        "approved_operation_id": None,
        "approved_action": None,
        "status": "proposed",
        "result": None,
    }


def decide(state, approve):
    if state["status"] != "proposed":
        raise ValueError("only a proposal can be reviewed")
    if approve:
        # Bind the retry key to the exact refund the reviewer saw.
        state["approved_operation_id"] = state["operation_id"]
        state["approved_action"] = deepcopy(state["action"])
        state["status"] = "approved"
    else:
        state["status"] = "rejected"


def matches_approval(state):
    same_id = state["operation_id"] == state["approved_operation_id"]
    return same_id and same_action(state["action"], state["approved_action"])


def resume(state, service, *, authorised, order_open, failure=None):
    if state["status"] != "approved":
        raise ValueError("action is not approved for execution")
    action = state["action"]
    amount = action["amount"]
    within_limit = type(amount) is int and 1 <= amount <= MAX_REFUND_DOLLARS
    allowed_now = authorised and order_open and within_limit
    if not matches_approval(state) or not allowed_now:
        state["status"] = "blocked"
        return

    # Persist this transition and operation ID before dispatch in a real system.
    state["status"] = "executing"
    try:
        result = service.refund(state["operation_id"], action, failure)
    except NotDispatched:
        state["status"] = "approved"  # Known not sent: retry with the same ID.
    except OutcomeUnknown:
        state["status"] = "unknown"  # Do not retry until reconciled.
    else:
        state["result"] = result
        state["status"] = "completed"


def reconcile(state, service):
    if state["status"] not in ("executing", "unknown"):
        raise ValueError("only an in-flight or unknown outcome needs reconciliation")
    found = service.lookup(state["operation_id"])
    if matches_approval(state) and same_action(found, state["approved_action"]):
        state["result"] = "refunded"
        state["status"] = "completed"
    else:
        state["status"] = "needs_review"  # Absence or conflict is not proof of failure.


def report(case, state, service):
    # Read the fake service separately so a request cannot stand in for a refund.
    operation_id = state["operation_id"]
    approved = state["approved_action"]
    recorded = service.lookup(operation_id)
    print(
        f"{case} | id={operation_id} status={state['status']} "
        f"requested_usd={state['action']['amount']} "
        f"approved_usd={approved['amount'] if approved else None} "
        f"recorded_usd={recorded['amount'] if recorded else None}"
    )


def demo():
    service = FakeRefundService()
    amount = 25  # Whole US dollars for the six proposals.

    approved = propose("op-1", "order-1", amount)
    decide(approved, True)
    saved = deepcopy(approved)  # Simulated checkpoint and process restart.
    resume(saved, service, authorised=True, order_open=True)
    report("restart", saved, service)
    assert saved["status"] == "completed" and saved["result"] == "refunded"
    assert service.lookup("op-1") == saved["approved_action"]

    rejected = propose("op-2", "order-2", amount)
    decide(rejected, False)
    try:
        resume(rejected, service, authorised=True, order_open=True)
    except ValueError:
        refused = True
    else:
        refused = False
    report("rejection", rejected, service)
    assert refused and rejected["status"] == "rejected"
    assert service.lookup("op-2") is None

    retry = propose("op-3", "order-3", amount)
    decide(retry, True)
    resume(retry, service, authorised=True, order_open=True, failure="before")
    report("before dispatch", retry, service)
    assert retry["status"] == "approved" and service.lookup("op-3") is None
    resume(retry, service, authorised=True, order_open=True)
    report("same-ID retry", retry, service)
    assert retry["status"] == "completed" and service.lookup("op-3") == retry["action"]

    unknown = propose("op-4", "order-4", amount)
    decide(unknown, True)
    resume(unknown, service, authorised=True, order_open=True, failure="after")
    report("response lost", unknown, service)
    assert unknown["status"] == "unknown"
    calls = service.calls
    reconcile(unknown, service)
    report("response reconciled", unknown, service)
    assert unknown["status"] == "completed" and service.calls == calls

    crashed = propose("op-crash", "order-6", amount)
    decide(crashed, True)
    crashed["status"] = "executing"  # Persisted before dispatch.
    service.refund(crashed["operation_id"], crashed["action"])
    saved = deepcopy(crashed)  # Restart before the result was recorded.
    report("crash checkpoint", saved, service)
    calls = service.calls
    reconcile(saved, service)
    report("crash reconciled", saved, service)
    assert saved["status"] == "completed" and service.calls == calls

    edited = propose("op-5", "order-5", amount)
    decide(edited, True)
    # Keep both amounts in policy so only the mismatch blocks the refund.
    edited_amount = amount + 5 if amount <= MAX_REFUND_DOLLARS - 5 else amount - 5
    edited["action"]["amount"] = edited_amount
    resume(edited, service, authorised=True, order_open=True)
    report("edited amount", edited, service)
    assert 1 <= edited_amount <= MAX_REFUND_DOLLARS and edited_amount != amount
    assert edited["status"] == "blocked" and service.lookup("op-5") is None

    # Four distinct refunds and one attempt that never reached dispatch.
    assert set(service.operations) == {"op-1", "op-3", "op-4", "op-crash"}
    assert service.calls == 5


if __name__ == "__main__":
    demo()
