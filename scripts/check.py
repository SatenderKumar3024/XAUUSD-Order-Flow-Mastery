#!/usr/bin/env python3
"""Check the course data, every local link, the handbook and for secrets."""
import json, re, subprocess, sys
from pathlib import Path
from urllib.parse import unquote
from pypdf import PdfReader
ROOT = Path(__file__).resolve().parents[1]; bad = []; D = json.loads((ROOT/'content/course.json').read_text(encoding='utf-8')); LS = D['lessons']
if [l['id'] for l in LS] != list(range(1, 25)): bad.append('lessons must be numbered 1 to 24')
for l in LS:
    n = f"lesson {l['id']}"
    if l['day'] != (l['id']-1)//4+1: bad.append(f'{n}: wrong day')
    if l['grade'] not in ('fact', 'method', 'unproven'): bad.append(f'{n}: unknown label')
    if not 0 <= l['quiz']['answer'] < len(l['quiz']['options']): bad.append(f'{n}: quiz answer missing')
    if any(len(r) != 3 or not all(r) for r in l['see']) or len(l['see']) < 3: bad.append(f'{n}: table needs three full rows')
    for k in ('question', 'title', 'answer', 'confirm', 'wrong_if', 'example', 'mistake', 'task'):
        if not l[k].strip(): bad.append(f'{n}: {k} is empty')
    if len(l['answer'].split()) > 75: bad.append(f"{n}: answer is {len(l['answer'].split())} words, keep it under 75")
    for g, p in l['guides']:
        if not 1 <= p <= D['guides'][g]['pages']: bad.append(f'{n}: guide {g} has no page {p}')
for g in D['guides'].values():
    if len(PdfReader(str(ROOT/'guides'/g['file'])).pages) != g['pages']: bad.append(f"{g['file']}: page count differs")
if len({l['question'] for l in LS}) != 24: bad.append('two lessons ask the same question')
files = [ROOT/f for f in subprocess.run(['git', 'ls-files', '-co', '--exclude-standard'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()]; links = 0
SECRET = re.compile(r'(ghp_\w{30,}|github_pat_\w{30,}|AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{32,}|-----BEGIN [A-Z ]*PRIVATE KEY)')
for f in files:
    if f.suffix in {'.pdf', '.woff2'} or not f.is_file(): continue
    s = f.read_text(encoding='utf-8'); r = f.relative_to(ROOT)
    if SECRET.search(s): bad.append(f'{r}: looks like a secret')
    if f.suffix != '.md': continue
    for l in re.findall(r'\]\(([^)\s]+)\)', s):
        if l.startswith(('http', '#')) or 'archive/refs' in l: continue
        links += 1
        if not (f.parent/unquote(l.split('#')[0])).exists(): bad.append(f'{r}: broken link {l}')
h = PdfReader(str(ROOT/'handbook/XAUUSD-Order-Flow-Handbook.pdf'))
if len(h.pages) != 29: bad.append(f'handbook has {len(h.pages)} pages, expected 29')
flat = lambda s: re.sub(r'\W', '', s).lower()
for l in LS:
    if flat(l['question']) not in flat(h.pages[l['id']+1].extract_text()): bad.append(f"handbook page {l['id']+2}: question missing")
print('\n'.join('FAIL '+b for b in bad) or f'PASS 24 lessons, {links} local links, {len(files)} files, 29 handbook pages, no secrets found'); sys.exit(bool(bad))
