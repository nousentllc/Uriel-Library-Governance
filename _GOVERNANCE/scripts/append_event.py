#!/usr/bin/env python3
"""Append a governance event without rewriting history.
Usage: python append_event.py EVENT_TYPE OBJECT_ID REASON
"""
from pathlib import Path
import json, sys, datetime, uuid
if len(sys.argv) < 4:
    print('Usage: append_event.py EVENT_TYPE OBJECT_ID REASON'); raise SystemExit(2)
root = Path(__file__).resolve().parents[1]
event = {
    'event_id': 'EVT-' + uuid.uuid4().hex[:12],
    'event_type': sys.argv[1],
    'timestamp': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'actor': 'human_or_controller',
    'object_id': sys.argv[2],
    'before': None,
    'after': None,
    'evidence': [],
    'reason': sys.argv[3]
}
with (root/'state/event_ledger.jsonl').open('a', encoding='utf-8') as f:
    f.write(json.dumps(event, ensure_ascii=False) + '\n')
print(json.dumps(event, indent=2))
