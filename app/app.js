'use strict';
(() => {
  const D = COURSE, KEY = 'xauusd-order-flow-v1', main = document.getElementById('main');
  const COLOR = { blue: '#2563EB', teal: '#0F766E', purple: '#7C3AED', green: '#15803D', amber: '#B45309', navy: '#1E2F4D' };
  const GRADE = { fact: ['Mostly fact', 'Well documented or simple arithmetic.'], method: ['A trader’s method', 'A useful way to read charts, not a law.'], unproven: ['Not proven', 'Useful words. Test the results yourself.'] };
  let S = { done: [], plan: [] };
  try { const x = JSON.parse(localStorage.getItem(KEY)); if (x && Array.isArray(x.done) && Array.isArray(x.plan)) S = { done: x.done.filter(Number.isInteger), plan: x.plan.filter(Number.isInteger) }; } catch {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch {} count(); };
  const set = (list, id, on) => { S[list] = on ? [...new Set([...S[list], id])] : S[list].filter(x => x !== id); save(); };
  const count = () => { document.getElementById('count').textContent = `${S.done.length} of ${D.lessons.length} lessons done`; };
  const el = (t, p = {}, ...k) => { const e = Object.assign(document.createElement(t), p); e.append(...k.flat()); return e; };
  const p = (s, c = '') => el('p', { textContent: s, className: c });
  const link = (href, s, c = '') => el('a', { href, textContent: s, className: c });

  function learn() {
    const n = D.lessons.find(l => !S.done.includes(l.id)), pc = Math.round(S.done.length / D.lessons.length * 100);
    main.append(el('h1', { textContent: 'Learn to read gold, one question at a time' }), p('24 short lessons over six days. Each has one picture, one small task and one question.'),
      el('div', { className: 'card' }, el('div', { className: 'next' }, el('div', {}, p(n ? 'Next lesson' : 'All lessons done', 'sm'), el('h3', { textContent: n ? n.question : 'Now practice what you learned' })), n ? link(`#/lesson/${n.id}`, S.done.length ? 'Continue' : 'Start', 'btn') : link('#/practice', 'Go to practice', 'btn')), el('div', { className: 'bar' }, el('i', { style: `width:${pc}%` }))));
    D.days.forEach(d => { const s = el('section', { className: 'day' }, el('h2', { textContent: `Day ${d.day}: ${d.title}` }), p(d.question), el('ol', {}, D.lessons.filter(l => l.day === d.day).map(l => el('li', { className: S.done.includes(l.id) ? 'ok' : '' }, el('a', { href: `#/lesson/${l.id}` }, el('span', { className: 'num', textContent: S.done.includes(l.id) ? '✓' : l.id }), el('span', {}, el('strong', { textContent: l.question }), el('small', { textContent: l.title }))))))); s.style.setProperty('--c', COLOR[d.color]); main.append(s); });
  }

  const table = rows => el('div', { className: 'tw' }, el('table', {}, el('thead', {}, el('tr', {}, ['What you see', 'What it may mean', 'Limit'].map(h => el('th', { textContent: h, scope: 'col' })))), el('tbody', {}, rows.map(r => el('tr', {}, r.map(c => el('td', { textContent: c })))))));
  const box = (c, t, s) => el('div', { className: 'box ' + c }, el('b', { textContent: t }), s);

  function quiz(q, after) {
    const msg = el('p', { role: 'status' }), bs = q.options.map((o, i) => { const b = el('button', { type: 'button', textContent: o }); b.onclick = () => { bs.forEach((x, j) => { x.disabled = true; if (j === q.answer) x.className = 'right'; }); if (i !== q.answer) b.className = 'wrong'; msg.textContent = (i === q.answer ? 'Correct. ' : `Not quite. The answer is “${q.options[q.answer]}”. `) + q.why; if (after) after(i === q.answer); }; return b; });
    return el('div', { className: 'card' }, el('strong', { textContent: q.question }), el('div', { className: 'opts' }, bs), msg);
  }

  function lesson(id) {
    const l = D.lessons.find(x => x.id === id); if (!l) return learn();
    const d = D.days[l.day - 1], pic = el('div', { className: 'pic' }); pic.innerHTML = l.svg; // our own drawing, built from scripts/diagrams.py
    const c = el('input', { type: 'checkbox', checked: S.done.includes(id) }); c.onchange = () => set('done', id, c.checked);
    main.append(p(`Day ${l.day}: ${d.title} · Lesson ${id} of ${D.lessons.length}`, 'sm'), el('h1', { textContent: l.question }), p(l.answer, 'ans'), el('span', { className: `grade g-${l.grade}`, textContent: `${GRADE[l.grade][0]}. ${GRADE[l.grade][1]}` }), pic,
      el('h2', { textContent: 'How to read it' }), table(l.see), el('div', { className: 'two' }, box('g', 'Confirmed when', l.confirm), box('r', 'Wrong when', l.wrong_if)),
      el('h2', { textContent: 'Example' }), p(l.example), el('div', { className: 'two' }, box('r', 'Common mistake', l.mistake), box('y', 'Your 10-minute task', l.task)),
      el('h2', { textContent: 'New words' }), el('dl', {}, l.words.map(([a, b]) => el('div', {}, el('dt', { textContent: a }), el('dd', { textContent: b })))),
      el('h2', { textContent: 'Check yourself' }), quiz(l.quiz), el('label', { className: 'chk', style: 'border:0;font-weight:700;margin-top:10px' }, c, 'I can explain this lesson in my own words'),
      p('From: ' + l.guides.map(([g, n]) => `${D.guides[g].title}, page ${n}`).join('; '), 'sm'),
      el('div', { className: 'foot' }, id > 1 ? link(`#/lesson/${id - 1}`, '← Back', 'btn alt') : link('#/learn', 'All lessons', 'btn alt'), id < D.lessons.length ? link(`#/lesson/${id + 1}`, 'Next lesson →', 'btn') : link('#/practice', 'Go to practice →', 'btn')));
  }

  function practice() {
    const host = el('div'), start = el('button', { type: 'button', textContent: 'Start 10 questions' });
    start.onclick = () => { const qs = D.lessons.map(l => l).sort(() => Math.random() - .5).slice(0, 10); let i = 0, right = 0;
      const step = () => { host.replaceChildren(); if (i === 10) { const again = el('button', { type: 'button', textContent: 'Try 10 more' }); again.onclick = start.onclick; host.append(el('h3', { textContent: `${right} of 10 correct` }), p(right > 7 ? 'Good. Now try reading real replays.' : 'Go back to the lessons you missed, then try again.'), again); return; }
        const next = el('button', { type: 'button', textContent: i === 9 ? 'See result' : 'Next question', hidden: true }); next.onclick = () => { i++; step(); };
        host.append(p(`Question ${i + 1} of 10`, 'sm'), quiz(qs[i].quiz, ok => { if (ok) right++; next.hidden = false; }), el('p', {}, next), link(`#/lesson/${qs[i].id}`, 'Open the lesson')); }; step(); };
    host.append(start);
    main.append(el('h1', { textContent: 'Practice' }), p('Use replay or a demo account. No real money.'), el('h2', { textContent: 'Quick test' }), host, el('h2', { textContent: '14-day replay plan' }), p('30 to 45 minutes a day.'),
      el('div', { className: 'card' }, D.plan.map(([d, t], i) => { const c = el('input', { type: 'checkbox', checked: S.plan.includes(i) }); c.onchange = () => set('plan', i, c.checked); return el('label', { className: 'chk' }, c, el('span', {}, el('strong', { textContent: d + ': ' }), t)); })));
  }

  const num = (v, d = 2) => v.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }), pct = v => num(v * 100, 1) + '%';
  function tool(title, note, fields, run) {
    const out = el('output'), ins = fields.map(([n, v]) => el('input', { type: 'number', step: 'any', value: v, name: n, inputMode: 'decimal' }));
    const go = () => { const x = ins.map(i => i.value === '' ? NaN : +i.value); out.replaceChildren(...(x.some(v => !Number.isFinite(v)) ? ['Fill in every box.'] : [run(...x)].flat())); };
    ins.forEach(i => { i.oninput = go; }); go();
    return el('section', { className: 'card' }, el('h3', { textContent: title }), p(note, 'sm'), fields.map(([n], i) => el('label', {}, n, ins[i])), out);
  }
  const big = s => el('b', { textContent: s });

  function tools() {
    main.append(el('h1', { textContent: 'Tools' }), p('Example numbers are filled in. Replace them with your own.'), el('div', { className: 'tools' },
      tool('GC level to XAUUSD', 'Take both prices in the same minute. Measure again every session.', [['GC price now', 3610.7], ['XAUUSD price now', 3594.5], ['Your level on GC', 3625]], (g, s, w) => { const r = Calc.basis(g, s, w); return [big(num(r.spot, 1)), `on your XAUUSD chart. Basis today: ${num(r.basis, 1)}. Draw a small zone around it.`]; }),
      tool('Position size', 'Check your broker’s contract page for ounces per lot. It differs between brokers.', [['Money at risk ($)', 50], ['Stop distance ($ per ounce)', 10], ['Spread and slippage ($ per ounce)', 0.5], ['Ounces in one lot (your broker)', ''], ['Smallest lot step', 0.01]], (r, st, c, oz, step) => { if (r <= 0 || st <= 0 || c < 0 || oz <= 0 || step <= 0) return 'Use numbers above zero.'; const x = Calc.size(r, st, c, oz, step), dp = Math.min(6, (String(step).split('.')[1] || '').length); return [big(`${num(x.lots, dp)} lots`), x.lots ? `Rounded down. Planned loss at the stop: $${num(x.loss)}. A price gap can make it larger.` : 'The smallest trade already risks more than you chose. No trade.']; }),
      tool('Odds and average result', 'With no skill, distance decides who wins.', [['Stop distance ($)', 10], ['Target distance ($)', 20], ['Costs ($ per ounce)', 0.5], ['Win rate you measured (%)', 35]], (st, t, c, w) => { if (st <= 0 || t <= 0 || c < 0 || w < 0 || w > 100) return 'Use positive distances and a win rate from 0 to 100.'; const x = Calc.odds(st, t, c, w / 100), a = Math.abs(x.average) < .005 ? 0 : x.average; return [big(`Break-even: ${pct(x.breakEven)}`), `No skill wins ${pct(x.noSkill)}. At ${w}% your average result is ${a < 0 ? '−' : a > 0 ? '+' : ''}$${num(Math.abs(a))} per ounce after costs.`]; }),
      tool('Yesterday’s levels', 'Use one feed and one day-start time.', [['High', 2040], ['Low', 2000], ['Close', 2030]], (h, l, c) => { if (h < l || c > h || c < l) return 'The close must sit between the low and the high.'; const x = Calc.levels(h, l, c); return [big(`Midpoint ${num(x.mid)}`), `Pivot ${num(x.pivot)}. First resistance ${num(x.r1)}. First support ${num(x.s1)}.`]; }),
      tool('How sure is my result?', 'A small sample can fool you.', [['Times it worked', 18], ['Total times tested', 30]], (k, n) => { if (n < 1 || k < 0 || k > n || k % 1 || n % 1) return 'Use whole numbers. “Worked” cannot be more than the total.'; const x = Calc.range(k, n); return [big(pct(x.rate)), `The true rate could be about ${num(x.low * 100, 0)}% to ${num(x.high * 100, 0)}%. ${n < 100 ? 'Keep testing.' : 'Test it on new data too.'}`]; }), clock()), el('p', {}, ''));
  }

  function clock() {
    const here = Intl.DateTimeFormat().resolvedOptions().timeZone, zones = [...new Set([here, 'Asia/Kolkata', 'America/Toronto', 'Europe/London', 'Asia/Dubai', 'Asia/Singapore', 'Australia/Sydney', 'UTC'])].filter(Boolean);
    const now = new Date(), day = el('input', { type: 'date', value: `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}` }), z = el('select', {}, zones.map(t => el('option', { value: t, textContent: t.replace(/_/g, ' ') + (t === here ? ' (yours)' : '') }))), out = el('output');
    const EV = [['London opens', 8, 0, 'Europe/London'], ['London gold auction, morning', 10, 30, 'Europe/London'], ['US data (CPI, jobs)', 8, 30, 'America/New_York'], ['London gold auction, afternoon', 15, 0, 'Europe/London'], ['Fed statement, on meeting days', 14, 0, 'America/New_York'], ['GC daily break starts', 17, 0, 'America/New_York']];
    const go = () => { if (!day.value) { out.textContent = 'Choose a date.'; return; } const [y, m, d] = day.value.split('-').map(Number); out.replaceChildren(el('dl', {}, EV.map(([n, h, mi, zone]) => { const t = Calc.zoned(y, m, d, h, mi, zone), f = new Intl.DateTimeFormat('en-GB', { timeZone: z.value, hour: '2-digit', minute: '2-digit' }).format(t), dd = new Intl.DateTimeFormat('en-GB', { timeZone: z.value, day: 'numeric' }).format(t); return el('div', { style: 'grid-template-columns:1fr auto' }, el('dt', { textContent: n }), el('dd', { textContent: f + (+dd !== d ? ' (next day)' : '') })); })), p('Usual times. Holidays and special events change them.', 'sm')); };
    day.onchange = z.onchange = go; go();
    return el('section', { className: 'card f' }, el('h3', { textContent: 'Session clock' }), p('Shows market times in your time zone. Clock changes are handled for you.', 'sm'), el('label', {}, 'Date', day), el('label', {}, 'Time zone', z), out);
  }

  function words() {
    const all = D.lessons.flatMap(l => l.words.map(([a, b]) => [a, b, l.id])).sort((a, b) => a[0].localeCompare(b[0])), box = el('input', { type: 'search', placeholder: 'Type a word, such as CVD', ariaLabel: 'Search words' }), dl = el('dl', { style: 'margin-top:14px' });
    const go = () => { const q = box.value.trim().toLowerCase(), hit = all.filter(([a, b]) => (a + ' ' + b).toLowerCase().includes(q)); dl.replaceChildren(...(hit.length ? hit.map(([a, b, i]) => el('div', {}, el('dt', { textContent: a }), el('dd', {}, b + ' ', link(`#/lesson/${i}`, `Lesson ${i}`)))) : [p('No match. Try a shorter word.')])); };
    box.oninput = go; go(); main.append(el('h1', { textContent: 'Words' }), p('Every short form in the course, in plain English.'), box, dl);
  }

  function route(first) {
    const [, page = 'learn', id] = location.hash.split('/'); main.replaceChildren(); count();
    ({ learn, practice, tools, words }[page] || (page === 'lesson' ? () => lesson(+id) : learn))();
    const tab = page === 'lesson' ? 'learn' : page; document.querySelectorAll('nav a').forEach(a => a.getAttribute('href') === '#/' + tab ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
    if (first !== true) { scrollTo(0, 0); main.focus({ preventScroll: true }); }
  }
  addEventListener('hashchange', route); route(true);
})();
