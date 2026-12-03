import json
from collections import defaultdict
from datetime import date

USAGE = [
    {'user': 'alice', 'tool': 'codex', 'tokens': 12000, 'tasks': 3, 'date': '2025-01-01'},
    {'user': 'alice', 'tool': 'claude-code', 'tokens': 8000, 'tasks': 2, 'date': '2025-01-01'},
    {'user': 'bob', 'tool': 'codex', 'tokens': 5000, 'tasks': 1, 'date': '2025-01-01'},
]

def load_usage(path=None):
    if path:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return USAGE

def daily_report(records, day=None):
    day = day or date.today().isoformat()
    ledger = defaultdict(lambda: {'tokens': 0, 'tasks': 0, 'tools': set()})
    for r in records:
        if r.get('date') != day:
            continue
        key = r['user']
        ledger[key]['tokens'] += int(r.get('tokens', 0))
        ledger[key]['tasks'] += int(r.get('tasks', 0))
        ledger[key]['tools'].add(r.get('tool', 'unknown'))
    return ledger

def value_score(tokens, tasks):
    if tasks == 0:
        return 0
    return round(tasks * 10 + min(tokens / 1000, 50), 1)

def print_report(ledger, day):
    print(f'AI Work Ledger - {day}')
    print('-' * 42)
    rows = sorted(ledger.items(), key=lambda kv: value_score(kv[1]['tokens'], kv[1]['tasks']), reverse=True)
    for user, data in rows:
        score = value_score(data['tokens'], data['tasks'])
        tools = ', '.join(sorted(data['tools']))
        tasks = data['tasks']
        tokens = data['tokens']
        print(f'{user:10} tasks={tasks:2} tokens={tokens:6} score={score:5} tools={tools}')
    if not rows:
        print('No usage records for this day.')

if __name__ == '__main__':
    records = load_usage()
    report_day = '2025-01-01'
    print_report(daily_report(records, report_day), report_day)