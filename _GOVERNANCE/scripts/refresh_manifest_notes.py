#!/usr/bin/env python3
"""Human-assisted manifest audit helper. Does not connect to ChatGPT Library APIs.
Prints entries that still need canonical IDs, substantive dates, or path resolution.
"""
from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
m = json.loads((root/'state/corpus_manifest.json').read_text(encoding='utf-8'))
for s in m['sources']:
    gaps=[]
    if not s.get('canonical_id'): gaps.append('canonical_id')
    if not s.get('substantive_date'): gaps.append('substantive_date')
    if not s.get('path'): gaps.append('path')
    if gaps: print(f"{s['source_id']}: {', '.join(gaps)}")
