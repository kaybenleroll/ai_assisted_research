import json
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/check/codex_routing_hook.py'


class RoutingHookTests(unittest.TestCase):
    def test_cli_decisions(self):
        with tempfile.TemporaryDirectory() as directory:
            policy = Path(directory) / 'policy.json'
            policy.write_text(json.dumps({'tasks': {'review': {'model': 'example-model', 'reasoning_effort': 'medium', 'reason': 'bounded review'}, 'exception': {'model': 'other-model', 'reasoning_effort': 'high', 'reason': 'explicit exception'}, 'inherit': {'inherit': True, 'reason': 'parent route'}}}))
            def run(payload):
                result = subprocess.run(['python3', '-I', str(SCRIPT), '--policy', str(policy)], input=json.dumps(payload), text=True, capture_output=True, check=True)
                return json.loads(result.stdout)['decision']
            args = {'task_name': 'review', 'model': 'example-model', 'reasoning_effort': 'medium'}
            self.assertEqual(run({'tool_name': 'collaborationspawn_agent', 'tool_input': args}), 'allow')
            for change in ({'model': 'other-model'}, {'reasoning_effort': None}, {'task_name': 'missing'}):
                self.assertEqual(run({'tool_name': 'collaborationspawn_agent', 'tool_input': args | change}), 'block')
            self.assertEqual(run({'tool_name': 'Bash', 'tool_input': args}), 'block')
            self.assertEqual(run({'tool_name': 'collaborationspawn_agent', 'tool_input': {'task_name': 'exception', 'model': 'other-model', 'reasoning_effort': 'high'}}), 'allow')
            self.assertEqual(run({'tool_name': 'collaborationspawn_agent', 'tool_input': {'task_name': 'inherit'}}), 'allow')
            self.assertEqual(run({'tool_name': 'collaborationspawn_agent', 'tool_input': {'task_name': 'inherit', 'model': 'example-model'}}), 'block')
            policy.unlink()
            self.assertEqual(run({'tool_name': 'collaborationspawn_agent', 'tool_input': args}), 'block')
            policy.write_text('{')
            self.assertEqual(run({'tool_name': 'collaborationspawn_agent', 'tool_input': args}), 'block')


    def test_invalid_inputs_and_inherited_values(self):
        with tempfile.TemporaryDirectory() as directory:
            policy = Path(directory) / 'policy.json'
            def run(raw, include_policy=True):
                cmd = ['python3', '-I', str(SCRIPT)]
                if include_policy:
                    cmd += ['--policy', str(policy)]
                return subprocess.run(cmd, input=raw, text=True, capture_output=True)
            request = {'tool_name': 'collaborationspawn_agent', 'tool_input': {'task_name': 't'}}
            policy.write_text(json.dumps({'tasks': {'t': {'inherit': True, 'reason': '  '}}}))
            self.assertEqual(json.loads(run(json.dumps(request)).stdout)['decision'], 'block')
            policy.write_text(json.dumps({'tasks': {'t': {'inherit': True, 'reason': 'allowed'}}}))
            request['tool_input'].update({'model': None, 'reasoning_effort': None})
            self.assertEqual(json.loads(run(json.dumps(request)).stdout)['decision'], 'allow')
            request['tool_input']['reasoning_effort'] = 'medium'
            self.assertEqual(json.loads(run(json.dumps(request)).stdout)['decision'], 'block')
            self.assertEqual(json.loads(run('{').stdout)['decision'], 'block')
            policy.write_text(json.dumps({'tasks': {'t': 'bad'}}))
            self.assertEqual(json.loads(run(json.dumps(request)).stdout)['decision'], 'block')
            result = run('{}', include_policy=False)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(result.stdout)['decision'], 'block')
            for args in (['--policy'], ['--unknown'], ['--help']):
                result = subprocess.run(
                    ['python3', '-I', str(SCRIPT), *args], input='{}',
                    text=True, capture_output=True, check=True,
                )
                self.assertEqual(json.loads(result.stdout)['decision'], 'block')


if __name__ == '__main__':
    unittest.main()
