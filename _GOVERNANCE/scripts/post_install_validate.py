#!/usr/bin/env python3
from pathlib import Path
import argparse, json, sys
try:
    import yaml
except Exception as exc:
    print(f"PyYAML is required: {exc}", file=sys.stderr); sys.exit(2)
SOURCE=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description="Validate a materialized installed governance tree against required deployment structure.")
parser.add_argument('--installed-tree', required=True, help='Path to the installed _GOVERNANCE directory or a materialized copy')
args=parser.parse_args(); target=Path(args.installed_tree).resolve()
policy=yaml.safe_load((SOURCE/'config/deployment.yaml').read_text(encoding='utf-8'))
errors=[]; warnings=[]
for d in policy['required_directories']:
    if not (target/d).is_dir(): errors.append(f'missing directory: {d}')
for f in policy['required_control_files']:
    if not (target/f).is_file(): errors.append(f'missing control file: {f}')
ls=target/'state/ledger_state.json'
if not ls.is_file(): errors.append('missing explicit ledger state: state/ledger_state.json')
else:
    state=json.loads(ls.read_text(encoding='utf-8'))
    c=state.get('ledgers',{}).get('conflict_ledger.jsonl',{})
    if not (target/'state/conflict_ledger.jsonl').exists() and not c.get('create_on_first_record',False): errors.append('absent conflict ledger lacks create-on-first-record declaration')
for pattern in policy.get('privacy_scan_patterns',[]):
    for p in target.rglob('*'):
        if p.is_file() and p.suffix.lower() in {'.md','.yaml','.yml','.json','.jsonl','.py','.txt','.cff'}:
            try: txt=p.read_text(encoding='utf-8')
            except Exception: continue
            if pattern in txt: warnings.append(f'privacy pattern {pattern!r} in {p.relative_to(target)}')
print('POST-INSTALL VALIDATION ' + ('FAILED' if errors else 'PASSED'))
for e in errors: print('ERROR:',e)
for w in sorted(set(warnings)): print('WARNING:',w)
sys.exit(1 if errors else 0)
