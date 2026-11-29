"""Exercise the published agent-loop sketch with deterministic collaborators."""

import pathlib
import types
import unittest


SOURCE = pathlib.Path(__file__).resolve().parents[2] / (
    "primer_building_ai_agents/primer_ai_agents_comprehensive.md"
)


class AgentLoopExampleTest(unittest.TestCase):
    def run_loop(self, responses, *, valid=True, stop=False, limit=10):
        section = SOURCE.read_text().split("### The Execution Loop Implementation", 1)[1]
        code = section.split("```python\n", 1)[1].split("\n```", 1)[0]
        calls = []
        responses = iter(responses)
        class AgentState:
            def __init__(self, **values):
                self.__dict__.update(values)
        def execute(name, arguments):
            calls.append((name, arguments))
            return {"status": "found"}
        namespace = {
            "AgentState": AgentState,
            "build_prompt": lambda state: state,
            "call_llm": lambda prompt: next(responses),
            "parse_tool_calls": lambda response: response.tool_calls,
            "execute_authorised_tool": execute,
            "validate_completion": lambda output, state: valid and bool(state.history),
            "should_stop": lambda state: stop,
        }
        exec(code, namespace)
        result = namespace["run_agent"]("find order", max_iterations=limit)
        return result, calls

    @staticmethod
    def tool_response():
        call = types.SimpleNamespace(name="get_order", arguments={"order_id": "123"})
        return types.SimpleNamespace(is_complete=lambda: False, tool_calls=[call])

    @staticmethod
    def final_response():
        return types.SimpleNamespace(is_complete=lambda: True, output="Order found")

    def test_tool_then_valid_completion_returns_answer(self):
        result, calls = self.run_loop([self.tool_response(), self.final_response()])
        self.assertEqual(result, {"status": "completed", "output": "Order found"})
        self.assertEqual(calls, [("get_order", {"order_id": "123"})])

    def test_invalid_completion_does_not_return_answer(self):
        result, _ = self.run_loop([self.tool_response(), self.final_response()], valid=False)
        self.assertEqual(result, {"status": "invalid_completion", "output": None})

    def test_iteration_limit_and_operational_stop_are_distinct(self):
        exhausted, _ = self.run_loop([self.tool_response()], limit=1)
        stopped, _ = self.run_loop([self.tool_response()], stop=True)
        self.assertEqual(exhausted["status"], "max_iterations_reached")
        self.assertEqual(stopped["status"], "stopped")
        self.assertIsNone(exhausted["output"])
        self.assertIsNone(stopped["output"])


if __name__ == "__main__":
    unittest.main()
