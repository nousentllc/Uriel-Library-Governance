#!/usr/bin/env python3
from pathlib import Path
import hashlib, json, re, sys
try:
    import yaml, jsonschema
except Exception as exc:
    print(f"Dependencies required: {exc}", file=sys.stderr); sys.exit(2)
ROOT=Path(__file__).resolve().parents[1]
errors=[]; warnings=[]
def sha256(p):
    h=hashlib.sha256(); h.update(p.read_bytes()); return h.hexdigest()
for p in sorted(ROOT.rglob('*.yaml')):
    try: yaml.safe_load(p.read_text(encoding='utf-8'))
    except Exception as exc: errors.append(f'YAML {p.relative_to(ROOT)}: {exc}')
for p in sorted(ROOT.rglob('*.json')):
    try: json.loads(p.read_text(encoding='utf-8'))
    except Exception as exc: errors.append(f'JSON {p.relative_to(ROOT)}: {exc}')
for p in sorted(ROOT.rglob('*.jsonl')):
    for i,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1):
        if not line.strip(): continue
        try: json.loads(line)
        except Exception as exc: errors.append(f'JSONL {p.relative_to(ROOT)} line {i}: {exc}')
sd=ROOT/'schemas'
def load(n): return json.loads((sd/n).read_text(encoding='utf-8'))
manifest=json.loads((ROOT/'state/corpus_manifest.json').read_text(encoding='utf-8'))
for i,obj in enumerate(manifest['sources']):
    try: jsonschema.validate(obj,load('source.schema.json'))
    except Exception as exc: errors.append(f'corpus source[{i}]: {getattr(exc,"message",exc)}')
for fn,sn in [('claim_ledger.jsonl','claim.schema.json'),('event_ledger.jsonl','event.schema.json')]:
    for i,line in enumerate((ROOT/'state'/fn).read_text(encoding='utf-8').splitlines(),1):
        if not line.strip(): continue
        try: jsonschema.validate(json.loads(line),load(sn))
        except Exception as exc: errors.append(f'{fn} line {i}: {getattr(exc,"message",exc)}')
state=json.loads((ROOT/'state/ledger_state.json').read_text(encoding='utf-8'))
jsonschema.validate(state,load('ledger_state.schema.json'))
conf=ROOT/'state/conflict_ledger.jsonl'; cm=state['ledgers']['conflict_ledger.jsonl']
if conf.exists():
    lines=[x for x in conf.read_text(encoding='utf-8').splitlines() if x.strip()]
    if len(lines)!=cm['record_count']: errors.append('conflict ledger record_count mismatch')
    for i,line in enumerate(lines,1):
        try: jsonschema.validate(json.loads(line),load('conflict.schema.json'))
        except Exception as exc: errors.append(f'conflict_ledger line {i}: {getattr(exc,"message",exc)}')
elif not (cm['record_count']==0 and cm['materialized'] is False and cm['create_on_first_record'] is True):
    errors.append('absent conflict ledger lacks valid explicit empty-state declaration')
pm=json.loads((ROOT/'package_manifest.json').read_text(encoding='utf-8'))
actual={str(p.relative_to(ROOT)):p for p in ROOT.rglob('*') if p.is_file() and p.name!='package_manifest.json'}
listed={x['path']:x for x in pm['files']}
for path in sorted(set(actual)-set(listed)): errors.append(f'manifest missing file: {path}')
for path in sorted(set(listed)-set(actual)): errors.append(f'manifest lists absent file: {path}')
for path,p in actual.items():
    if path in listed:
        if p.stat().st_size!=listed[path]['bytes']: errors.append(f'byte mismatch: {path}')
        if sha256(p)!=listed[path]['sha256']: errors.append(f'hash mismatch: {path}')
if pm.get('file_count_excluding_manifest')!=len(actual): errors.append('manifest file count mismatch')
patterns=[r'file_000000[0-9a-f]+',r'external-gdrive:',r'/Users/',r'/home/',r'/mnt/data/']
for p in actual.values():
    rel=str(p.relative_to(ROOT))
    if rel in {'config/deployment.yaml','scripts/validate_package.py','scripts/post_install_validate.py'}: continue
    if p.suffix.lower() not in {'.md','.yaml','.yml','.json','.jsonl','.py','.txt','.cff'}: continue
    try: txt=p.read_text(encoding='utf-8')
    except Exception: continue
    for pat in patterns:
        if re.search(pat,txt): errors.append(f'public-sanitization pattern {pat!r} in {p.relative_to(ROOT)}')
if errors:
    print('VALIDATION FAILED'); [print('-',e) for e in errors]; sys.exit(1)
print('VALIDATION PASSED')
print(f'Package version: {pm.get("version")}')
print(f'Files excluding manifest: {len(actual)}')
print(f'Template sources: {len(manifest["sources"])}')
print('Syntax, schema, manifest, hash, empty-state, and public-sanitization checks: OK')
