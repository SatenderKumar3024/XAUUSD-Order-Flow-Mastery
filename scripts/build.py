#!/usr/bin/env python3
"""Build everything from content/course.json: diagrams, lessons, glossary, README table, app and handbook.

    python scripts/build.py           # all of it
    python scripts/build.py --no-pdf  # skip the handbook PDF (no browser needed)
"""
import base64, html, json, sys
from pathlib import Path
import diagrams as DG
ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT/'content/course.json').read_text(encoding='utf-8')); LS = D['lessons']; e = html.escape
GRADE = {'fact': ('Mostly fact', 'Well documented or simple arithmetic.'), 'method': ('A trader’s method', 'A useful way to read charts, not a law.'), 'unproven': ('Not proven', 'Useful words. Test the results yourself.')}
BAND = {'blue': ('#2563EB', '#12326B'), 'teal': ('#0F766E', '#0A4A46'), 'purple': ('#7C3AED', '#371763'), 'green': ('#15803D', '#0F4A24'), 'amber': ('#B45309', '#6B3206'), 'navy': ('#1E2F4D', '#081426')}
name = lambda l: f"{l['id']:02d}-{l['slug']}"
def write(path, s): path = ROOT/path; path.parent.mkdir(parents=True, exist_ok=True); path.write_text(s.rstrip()+'\n', encoding='utf-8')
def body(l): return getattr(DG, f"d{l['id']}")()


def figures():
    for l in LS:
        write(f'diagrams/{name(l)}.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 746 304" width="746" height="304" role="img" aria-label="{e(DG.ALT[l["id"]-1])}"><title>{e(l["title"])}</title><rect x=".5" y=".5" width="745" height="303" rx="8" fill="#fff" stroke="#DDD6C4"/><g transform="translate(20 14)">{body(l)}</g><text x="726" y="297" font-family="Arial, sans-serif" font-size="10.5" fill="#475569" text-anchor="end">Drawn example, not a real chart</text></svg>')


def banner():
    G = DG; s = G.R(0, 0, 1200, 300, G.NAVY)+''.join(G.R(660, 24+k*21, 516, 6, '#24508F', op=.3+.12*(k % 3)) for k in range(12))+G.R(660, 62, 516, 13, '#E5532D')+G.R(660, 224, 516, 13, '#F59E0B')
    s += G.P([(664, 160), (720, 204), (762, 222), (800, 216), (850, 150), (890, 166), (960, 78), (1000, 78), (1050, 140), (1090, 120), (1172, 170)], '#fff', 3)+''.join(G.C(x, y, r, c, '#fff', 2) for x, y, r, c in ((752, 220, 14, G.DOWN), (782, 219, 18, G.DOWN), (962, 80, 18, G.UP), (992, 79, 13, G.UP), (1052, 138, 9, G.DOWN)))
    f = "font-family=\"'Playfair Display', Georgia, serif\" font-weight=\"700\""
    s += f'<text x="48" y="120" {f} font-size="66" fill="{G.GOLD}">XAUUSD</text><text x="48" y="176" {f} font-size="42" fill="#fff">Order Flow Mastery</text>'+G.T(48, 222, 'Read the level. Read the orders. Respect the odds.', 20, '#F4E3B2', 'start')+G.T(48, 262, 'Satender Kumar', 16, '#C3CBD9', 'start')
    write('diagrams/banner.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" role="img" aria-label="XAUUSD Order Flow Mastery by Satender Kumar">{s}</svg>')


def lessons():
    for i, l in enumerate(LS):
        q = l['quiz']; back = f"[← {LS[i-1]['title']}]({name(LS[i-1])}.md)" if i else '[← All lessons](../README.md#the-lessons)'
        nxt = f"[{LS[i+1]['title']} →]({name(LS[i+1])}.md)" if i < len(LS)-1 else '[Practice →](../practice/README.md)'
        write(f'lessons/{name(l)}.md', f"""<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# {l['question']}

**Lesson {l['id']} of {len(LS)} · Day {l['day']}: {D['days'][l['day']-1]['title']} · {l['title']}**

{l['answer']}

> **How sure is this?** {GRADE[l['grade']][0]}. {GRADE[l['grade']][1]}

![{DG.ALT[i]}](../diagrams/{name(l)}.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
""" + '\n'.join('| '+' | '.join(r)+' |' for r in l['see']) + f"""

- **Confirmed when:** {l['confirm']}
- **Wrong when:** {l['wrong_if']}

## Example

{l['example']}

## Common mistake

{l['mistake']}

## Your 10-minute task

{l['task']}

## New words

""" + '\n'.join(f'- **{a}:** {b}' for a, b in l['words']) + f"""

## Check yourself

{q['question']}

""" + '\n'.join(f"{'ABC'[k]}. {o}  " for k, o in enumerate(q['options'])) + f"""

<details><summary>Show the answer</summary>

**{'ABC'[q['answer']]}. {q['options'][q['answer']]}.** {q['why']}

</details>

---

From: """ + '; '.join(f"[{D['guides'][g]['title']}](../guides/{D['guides'][g]['file']}), page {p}" for g, p in l['guides']) + f"\n\n{back} · {nxt}")


def words():
    ws = sorted(((a, b, l) for l in LS for a, b in l['words']), key=lambda x: x[0].lower())
    write('reference/glossary.md', '<!-- Built from content/course.json. -->\n# Words\n\n| Word | Meaning | Lesson |\n|---|---|---|\n'+'\n'.join(f"| **{a}** | {b} | [{l['id']}](../lessons/{name(l)}.md) |" for a, b, l in ws))
    return ws


def readme():
    t = ''
    for d in D['days']:
        t += f"\n### Day {d['day']}: {d['title']}\n\n*{d['question']}*\n\n| | Question | Topic |\n|---:|---|---|\n"+''.join(f"| {l['id']} | [{l['question']}](lessons/{name(l)}.md) | {l['title']} |\n" for l in LS if l['day'] == d['day'])
    s = (ROOT/'README.md').read_text(encoding='utf-8'); a, r = s.split('<!-- lessons:start -->'); _, z = r.split('<!-- lessons:end -->')
    write('README.md', f'{a}<!-- lessons:start -->\n{t}\n<!-- lessons:end -->{z}')


def fonts(items):
    return ''.join(f"@font-face{{font-family:{f};font-weight:{w};font-style:{s};src:url(data:font/woff2;base64,{base64.b64encode((ROOT/'handbook/fonts'/f'{n}-latin-{w}-{s}.woff2').read_bytes()).decode()}) format('woff2')}}" for f, n, w, s in items)


def app():
    data = {k: D[k] for k in ('guides', 'days', 'plan')}
    data['lessons'] = [dict(l, svg=f'<svg viewBox="0 0 706 264" role="img" aria-label="{e(DG.ALT[l["id"]-1])}">{body(l)}</svg>') for l in LS]
    s = (ROOT/'app/template.html').read_text(encoding='utf-8')
    for k, v in (('/*FONTS*/', fonts([('Manrope', 'manrope', 500, 'normal'), ('Manrope', 'manrope', 700, 'normal'), ('Playfair', 'playfair-display', 700, 'normal')])), ('/*DATA*/', json.dumps(data, ensure_ascii=False).replace('</', '<\\/')), ('/*CALC*/', (ROOT/'app/calc.js').read_text(encoding='utf-8')), ('/*APP*/', (ROOT/'app/app.js').read_text(encoding='utf-8'))): s = s.replace(k, v, 1)
    write('app/index.html', s)


def handbook(ws):
    import handbook as H
    write('handbook/handbook.html', H.page(D, LS, ws, GRADE, BAND, DG, fonts([('Manrope', 'manrope', w, 'normal') for w in (500, 600, 700, 800)]+[('Playfair', 'playfair-display', 700, 'normal'), ('Playfair', 'playfair-display', 500, 'italic')])))


figures(); banner(); lessons(); W = words(); readme(); app(); handbook(W)
print(f'Built {len(LS)} lessons, {len(LS)} diagrams, {len(W)} words, the app and the handbook page')
if '--no-pdf' not in sys.argv:
    import handbook as H
    H.pdf(ROOT)
