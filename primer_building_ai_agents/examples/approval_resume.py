"""Deterministic approval and resume demonstration; not a production service."""

from copy import deepcopy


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
            if self.operations[operation_id] != action:
                raise ValueError("operation ID reused for different action")
        else:
            self.operations[operation_id] = deepcopy(action)
        if failure == "after":
            raise OutcomeUnknown()
        return "refunded"

    def lookup(self, operation_id):
        return deepcopy(self.operations.get(operation_id))


def propose(operation_id, order_id, amount):
    return {"operation_id": operation_id,
            "action": {"order_id": order_id, "amount": amount},
            "approved_action": None, "status": "proposed", "result": None}


def decide(state, approve):
    if state["status"] != "proposed":
        raise ValueError("only a proposal can be reviewed")
    if approve:
        state["approved_action"] = deepcopy(state["action"])
        state["status"] = "approved"
    else:
        state["status"] = "rejected"


def resume(state, service, *, authorised, order_open, failure=None):
    if state["status"] != "approved":
        raise ValueError("action is not approved for execution")
    action = state["action"]
    if (action != state["approved_action"] or not authorised or not order_open
            or type(action["amount"]) is not int or not 1 <= action["amount"] <= 50):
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
    if found == state["approved_action"]:
        state["result"] = "refunded"
        state["status"] = "completed"
    else:
        state["status"] = "needs_review"  # Absence or conflict is not proof of failure.


def demo():
    service = FakeRefundService()
    approved = propose("op-1", "order-1", 25)
    decide(approved, True)
    saved = deepcopy(approved)  # Simulated checkpoint and process restart.
    resume(saved, service, authorised=True, order_open=True)
    assert saved["status"] == "completed" and saved["result"] == "refunded"

    rejected = propose("op-2", "order-2", 25)
    decide(rejected, False)
    try:
        resume(rejected, service, authorised=True, order_open=True)
    except ValueError:
        pass
    else:
        raise AssertionError("rejected action ran")
    assert service.lookup("op-2") is None

    retry = propose("op-3", "order-3", 25)
    decide(retry, True)
    resume(retry, service, authorised=True, order_open=True, failure="before")
    assert retry["status"] == "approved"
    resume(retry, service, authorised=True, order_open=True)
    assert retry["status"] == "completed" and service.lookup("op-3") == retry["action"]

    unknown = propose("op-4", "order-4", 25)
    decide(unknown, True)
    resume(unknown, service, authorised=True, order_open=True, failure="after")
    assert unknown["status"] == "unknown"
    calls = service.calls
    reconcile(unknown, service)
    assert unknown["status"] == "completed" and service.calls == calls

    crashed = propose("op-crash", "order-6", 25)
    decide(crashed, True)
    crashed["status"] = "executing"  # Persisted before dispatch.
    service.refund(crashed["operation_id"], crashed["action"])
    saved = deepcopy(crashed)  # Restart before the result was recorded.
    reconcile(saved, service)
    assert saved["status"] == "completed"

    edited = propose("op-5", "order-5", 25)
    decide(edited, True)
    edited["action"]["amount"] = 30
    resume(edited, service, authorised=True, order_open=True)
    assert edited["status"] == "blocked" and service.lookup("op-5") is None
    print("approve/resume, reject, retry, reconcile, crash and edited action: PASS")


if __name__ == "__main__":
    demo()
