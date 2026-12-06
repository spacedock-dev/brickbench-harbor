"""Check stock Harbor trial results for all 300 distinct BrickBench oracles."""
import json
import sys
from pathlib import Path


def main(job):
    job = Path(job)
    tasks = {f'{prefix}-{n:03}': split for prefix, split in
             [('model', 'model'), ('set', 'set'), ('alt', 'alt-build')] for n in range(1, 101)}
    passed, seen, errors = set(), set(), []
    for path in sorted(job.glob('*/result.json')):
        r = json.loads(path.read_text())
        task = Path(r.get('task_id', {}).get('path', '')).name
        if task not in tasks or task in seen:
            errors.append(f'unexpected or duplicate: {path.parent.name}')
            continue
        seen.add(task)
        v = path.parent / 'verifier/verification.json'
        report = json.loads(v.read_text()) if v.is_file() else {}
        reward = (r.get('verifier_result') or {}).get('rewards', {}).get('reward')
        if (not r.get('exception_info') and (r.get('agent_info') or {}).get('name') == 'oracle'
                and reward == 1 and report.get('valid') is True and report.get('split') == tasks[task]):
            passed.add(task)
        else:
            errors.append(f'{task}: exception, missing/wrong verifier report, agent, or reward')
    for split in ('model', 'set', 'alt-build'):
        print(f'{split}: {sum(tasks[t] == split for t in passed)}/100')
    if errors or passed != set(tasks):
        print('\n'.join(errors), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
