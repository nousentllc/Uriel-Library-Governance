#!/usr/bin/env python3
from pathlib import Path
import argparse, json, sys
try:
    import jsonschema
except Exception as exc:
    print(f"jsonschema is required: {exc}", file=sys.stderr); sys.exit(2)
ROOT = Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description="Validate and append one conflict record, creating the ledger on first use.")
parser.add_argument('record', help='JSON file containing one conflict record')
args=parser.parse_args()
record=json.loads(Path(args.record).read_text(encoding='utf-8'))
schema=json.loads((ROOT/'schemas/conflict.schema.json').read_text(encoding='utf-8'))
jsonschema.validate(record,schema)
ledger=ROOT/'state/conflict_ledger.jsonl'
with ledger.open('a',encoding='utf-8') as fh: fh.write(json.dumps(record,separators=(',',':'))+'\n')
state_path=ROOT/'state/ledger_state.json'
state=json.loads(state_path.read_text(encoding='utf-8'))
meta=state['ledgers']['conflict_ledger.jsonl']; meta['materialized']=True; meta['create_on_first_record']=False; meta['record_count']=meta.get('record_count',0)+1
state_path.write_text(json.dumps(state,indent=2)+'\n',encoding='utf-8')
print(f"Appended {record.get('conflict_id','record')} to {ledger}")
