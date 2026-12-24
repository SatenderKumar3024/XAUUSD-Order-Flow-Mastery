"""The printable handbook: one page per lesson."""
import html, json
from pathlib import Path
from draw import *
e = html.escape
CSS = '''@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}html,body{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}body{font:500 15px/1.5 Manrope;color:#172033}.page{position:relative;width:794px;height:1123px;overflow:hidden;break-after:page;background:#F8F6F0}.page:last-child{break-after:auto}h1,h2,h3,p,dl,dd,ol,ul{margin:0;padding:0}h1{font:700 36px/1.15 Playfair;font-variant-numeric:lining-nums;text-wrap:balance}h2{font:700 19px/1.2 Playfair;font-variant-numeric:lining-nums;margin:13px 0 5px}a{color:inherit;text-decoration:none}
.top{padding:20px 44px 14px;color:#fff;border-bottom:4px solid #D4AF37}.top div{color:#F4E3B2;font-weight:700;font-size:14px;margin-bottom:7px}.in{padding:14px 44px 0}.ans{font-size:17.5px;line-height:1.48;font-weight:600}.gr{font-weight:700;font-size:13.5px;margin-top:7px;color:var(--c)}.pic{background:#fff;border:1px solid #DDD6C4;border-radius:8px;margin-top:10px;padding:8px 0}.pic svg{width:640px;display:block;margin:auto}
table{border-collapse:collapse;width:100%;background:#fff;border:1px solid #DDD6C4;font-size:14px}th{background:#081426;color:#fff;font-size:13px}th,td{text-align:left;padding:7px 11px;line-height:1.36;vertical-align:top}tr+tr td{border-top:1px solid #DDD6C4}.two{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:11px}.b{border-radius:7px;padding:9px 13px;font-size:14px;line-height:1.42}.b b{display:block}.g{background:#E4F1E8}.g b{color:#15803D}.r{background:#FBE9EA}.r b{color:#B91C1C}.y{background:#FBF3DA}.y b{color:#7A5D0C}.n{background:#E6EDFD}.n b{color:#1D4FD0}
.w{display:grid;grid-template-columns:1fr 1fr;gap:3px 24px;font-size:14px;line-height:1.4}.w b{color:var(--c)}.pn{position:absolute;bottom:20px;left:44px;right:44px;display:flex;justify-content:space-between;font-size:12.5px;font-weight:600;color:#475569}.pad{padding:48px 48px 0}.lead{font-size:18px;margin-top:8px;color:#334155}
.toc a{display:flex;gap:10px;font-weight:600;line-height:1.7;font-size:14.6px}.toc i{font-style:normal;width:22px;color:var(--c);font-weight:800}.toc em{margin-left:auto;font-style:normal}.toc h3{font:700 18px Playfair;color:var(--c);border-top:2px solid var(--c);margin-top:10px;padding-top:6px;font-variant-numeric:lining-nums}
.st{display:grid;grid-template-columns:40px 1fr;gap:14px;padding:11px 0;border-top:1px solid #DDD6C4}.st i{font:700 26px/1 Playfair;color:#8A6A10;font-variant-numeric:lining-nums}.gl{columns:2;column-gap:28px;font-size:14.5px;line-height:1.42}.gl p{break-inside:avoid;padding:4px 0;border-top:1px solid #DDD6C4}.gl b{color:#7A5D0C}
.cover{background:#081426;color:#fff}@media print{.page{zoom:.99965}}@media screen{body{background:#2a3342;padding:24px 0}.page{margin:0 auto 24px}}'''


def cover():
    s = R(26, 26, 742, 1071, 'none', GOLD, 1.4)+T(397, 120, 'THE LEARNER’S HANDBOOK', 15, '#F4E3B2')
    s += f'<text x="397" y="236" font-family="Playfair" font-size="104" font-weight="700" fill="{GOLD}" text-anchor="middle">XAUUSD</text><text x="397" y="296" font-family="Playfair" font-size="42" font-weight="700" fill="#fff" text-anchor="middle">Order Flow Mastery</text><text x="397" y="338" font-family="Playfair" font-style="italic" font-weight="500" font-size="22" fill="#F4E3B2" text-anchor="middle">Read the level. Read the orders. Respect the odds.</text>'
    x0, y0 = 97, 410; s += R(x0, y0, 600, 400, '#0B1D3E', '#24508F', 1, 6)
    for k in range(16): s += R(x0+1, y0+12+k*24, 598, 7, '#24508F', op=.18+.1*(k % 3))
    s += R(x0+1, y0+70, 598, 15, '#E5532D', op=.9)+R(x0+1, y0+318, 598, 15, '#F59E0B', op=.9)+R(x0+60, y0+178, 210, 12, '#F59E0B', op=.6)
    s += P([(98, 600), (150, 670), (190, 742), (214, 726), (240, 738), (300, 650), (340, 668), (420, 556), (450, 580), (520, 482), (540, 474), (562, 486), (610, 572), (640, 556), (696, 620)], '#fff', 2.4)
    for x, y, r, c in ((190, 736, 17, DOWN), (216, 734, 12, DOWN), (242, 736, 20, DOWN), (518, 484, 19, UP), (544, 482, 15, UP), (610, 570, 10, DOWN), (420, 558, 9, UP)): s += C(x, y, r, c, '#fff', 1.6)
    for x, n, m in ((190, '24', 'lessons'), (397, '6', 'study days'), (604, '14', 'days of replay')): s += f'<text x="{x}" y="900" font-family="Playfair" font-size="46" font-weight="700" fill="{GOLD}" text-anchor="middle" style="font-variant-numeric:lining-nums">{n}</text>'+T(x, 926, m, 15, '#F4E3B2')
    return f'<section class="page cover"><svg viewBox="0 0 794 1123" width="794" height="1123">{s}{T(397, 1012, "SATENDER KUMAR", 24, "#fff")}{T(397, 1050, "Education only, not financial advice. Pictures are drawn examples.", 13, "#C3CBD9")}</svg></section>'


def page(D, LS, ws, GRADE, BAND, DG, fonts):
    out = [cover()]
    def add(b, foot='XAUUSD Order Flow Mastery', attr=''): out.append(f'<section class="page" {attr}>{b}<div class="pn"><span>{foot}</span><span>{len(out)+1}</span></div></section>')
    toc = ''.join(f'<div style="--c:{BAND[d["color"]][0]}"><h3>Day {d["day"]}: {e(d["title"])}</h3>'+''.join(f'<a href="#l{l["id"]}"><i>{l["id"]}</i>{e(l["question"])}<em>{l["id"]+2}</em></a>' for l in LS if l['day'] == d['day'])+'</div>' for d in D['days'])
    add(f'<div class="pad toc"><h1>One question per page</h1><p class="lead">Read the answer, study the picture, do the task. Four pages a day for six days. Each page says how sure the idea is: mostly fact, a trader’s method, or not proven.</p>{toc}</div>')
    for l in LS:
        c, dk = BAND[D['days'][l['day']-1]['color']]; q = l['quiz']
        add(f'''<div class="top" style="background:{dk}"><div>Day {l['day']} · Lesson {l['id']} of {len(LS)} · {e(l['title'])}</div><h1>{e(l['question'])}</h1></div><div class="in"><p class="ans">{e(l['answer'])}</p><p class="gr">{GRADE[l['grade']][0]}. {GRADE[l['grade']][1]}</p><div class="pic"><svg viewBox="0 0 706 264">{getattr(DG, f"d{l['id']}")()}</svg></div>
<h2>How to read it</h2><table><tr><th>What you see</th><th>What it may mean</th><th>Limit</th></tr>{''.join('<tr>'+''.join(f'<td>{e(x)}</td>' for x in r)+'</tr>' for r in l['see'])}</table>
<div class="two"><div class="b g"><b>Confirmed when</b>{e(l['confirm'])}</div><div class="b r"><b>Wrong when</b>{e(l['wrong_if'])}</div><div class="b n"><b>Example</b>{e(l['example'])}</div><div class="b r"><b>Common mistake</b>{e(l['mistake'])}</div></div>
<div class="b y" style="margin-top:12px"><b>Your 10-minute task</b>{e(l['task'])}</div><h2>New words</h2><div class="w">{''.join(f'<span><b>{e(a)}:</b> {e(b)}</span>' for a, b in l['words'])}</div></div>''', f"From: {'; '.join(D['guides'][g]['title']+', p. '+str(p) for g, p in l['guides'])}", f'id="l{l["id"]}" style="--c:{c}"')
    six = [('Time', 'Is it a busy hour, with no major news close?'), ('Level', 'Is price at a level you marked before the session?'), ('Liquidity', 'Are waiting orders still there as price arrives?'), ('Delta', 'Does CVD agree with the idea, or show absorption at the level?'), ('Footprint', 'Is one clear pattern confirmed by a closed candle?'), ('Risk', 'Are the exit price and the size written down?')]
    add('<div class="pad"><h1>Your routine on one page</h1><p class="lead">Ask the same six questions in the same order. Any “no” means no trade.</p><div style="margin-top:14px">'+''.join(f'<div class="st"><i>{i+1}</i><span><b>{a}</b><br>{b}</span></div>' for i, (a, b) in enumerate(six))+'</div><h2>Formulas you need</h2><table>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in (('Spot level', 'GC level − (GC now − spot now)'), ('Delta', 'buys at the ask − sells at the bid'), ('Ounces', 'money at risk ÷ (stop distance + costs)'), ('Lots', 'ounces ÷ ounces per lot at your broker, rounded down'), ('Chance of target first, no skill', 'stop ÷ (stop + target)'), ('Break-even win rate', '(stop + costs) ÷ (stop + target)'), ('Midpoint', '(high + low) ÷ 2'), ('Pivot', '(high + low + close) ÷ 3')))+'</table><h2>After every replay</h2><p>Write the date, level, wall, delta, footprint, your read, your exit and the result. Log the trades you skipped too. Thirty examples is a start, not proof.</p><div class="b r" style="margin-top:16px"><b>Practice only</b>Use replay or a demo account. Finishing this handbook does not mean you are ready to trade real money.</div></div>')
    half = (len(ws)+1)//2
    for k, part in enumerate((ws[:half], ws[half:])):
        add(f'<div class="pad"><h1>Words{", continued" if k else ""}</h1><p class="lead" style="margin-bottom:10px">The number is the lesson.</p><div class="gl">'+''.join(f'<p><b>{e(a)}</b> {e(b)} <a href="#l{l["id"]}">({l["id"]})</a></p>' for a, b, l in part)+'</div></div>')
    return f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="author" content="Satender Kumar"><title>XAUUSD Order Flow Mastery: The Learner’s Handbook</title><style>{fonts}{CSS}</style></head><body>'+'\n'.join(out)+'</body></html>'


def pdf(root):
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader, PdfWriter
    target = root/'handbook/XAUUSD-Order-Flow-Handbook.pdf'
    with sync_playwright() as pw:
        b = pw.chromium.launch(); p = b.new_page(viewport={'width': 850, 'height': 1200}); p.goto((root/'handbook/handbook.html').as_uri()); p.evaluate('document.fonts.ready')
        bad = p.evaluate('''()=>[...document.querySelectorAll('.page')].flatMap((s,i)=>{const o=s.getBoundingClientRect(),k=s.querySelector('.in,.pad');if(!k)return[];const r=k.getBoundingClientRect();return r.bottom-o.top>1080?['page '+(i+1)+' text ends at '+Math.round(r.bottom-o.top)]:[]})''')
        p.pdf(path=str(target), prefer_css_page_size=True, print_background=True); b.close()
    w = PdfWriter(clone_from=PdfReader(str(target))); D = json.loads((root/'content/course.json').read_text(encoding='utf-8'))
    for i, t in enumerate(['Cover', 'Contents']+[f"{l['id']}. {l['title']}" for l in D['lessons']]+['Your routine', 'Words', 'Words, continued']): w.add_outline_item(t, i)
    w.add_metadata({'/Title': 'XAUUSD Order Flow Mastery: The Learner’s Handbook', '/Author': 'Satender Kumar', '/Creator': ''}); w.write(str(target))
    print(f'Handbook: {len(w.pages)} pages, {len(bad)} pages too full'); [print('  ', x) for x in bad]
    if bad: raise SystemExit(1)
