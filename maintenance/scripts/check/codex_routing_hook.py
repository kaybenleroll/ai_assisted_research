#!/usr/bin/env python3
"""Validate requested Codex subagent routing against an explicit task policy."""
import argparse
import json
import sys
from pathlib import Path


def decide(payload, policy):
    if not isinstance(payload, dict) or payload.get('tool_name') != 'collaborationspawn_agent':
        return False, 'unexpected tool payload'
    args = payload.get('tool_input')
    if not isinstance(args, dict) or not isinstance(policy, dict):
        return False, 'invalid input or policy'
    tasks = policy.get('tasks')
    name = args.get('task_name')
    if not isinstance(tasks, dict) or not isinstance(name, str) or name not in tasks:
        return False, 'task has no routing decision'
    decision = tasks[name]
    if not isinstance(decision, dict):
        return False, 'invalid task decision'
    if decision.get('inherit') is True:
        if not isinstance(decision.get('reason'), str) or not decision['reason'].strip():
            return False, 'inherited decision requires reason'
        if args.get('model') is not None or args.get('reasoning_effort') is not None:
            return False, 'inherited decision forbids explicit overrides'
        return True, 'inheritance requested; actual settings unknown'
    if 'inherit' in decision:
        return False, 'invalid inheritance decision'
    model, effort = decision.get('model'), decision.get('reasoning_effort')
    if not all(isinstance(v, str) and v.strip() for v in (model, effort, decision.get('reason'))):
        return False, 'task decision requires model, effort and reason'
    if args.get('model') != model or args.get('reasoning_effort') != effort:
        return False, 'requested model or effort differs from task decision'
    return True, 'requested routing matches task decision'


def main():
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    parser.add_argument('--policy', type=Path)
    try:
        args = parser.parse_args()
    except SystemExit:
        print(json.dumps({'decision': 'block', 'reason': 'invalid hook arguments'}))
        return
    if args.policy is None:
        print(json.dumps({'decision': 'block', 'reason': 'missing policy argument'}))
        return
    try:
        payload = json.load(sys.stdin)
        policy = json.loads(args.policy.read_text(encoding='utf-8'))
        allowed, reason = decide(payload, policy)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError):
        allowed, reason = False, 'cannot read routing payload or policy'
    print(json.dumps({'decision': 'allow' if allowed else 'block', 'reason': reason}))


if __name__ == '__main__':
    main()
