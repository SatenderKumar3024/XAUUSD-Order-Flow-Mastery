// Checks the calculators against the worked examples in the guides. Run: node scripts/test-calc.js
const C = require('../app/calc.js'); let bad = 0, n = 0;
const near = (name, got, want, tol = 0.006) => { n++; if (!(Math.abs(got - want) <= tol)) { bad++; console.log(`FAIL ${name}: got ${got}, expected ${want}`); } };
let r = C.basis(3610.7, 3594.5, 3625); near('basis', r.basis, 16.2); near('spot level', r.spot, 3608.8);
r = C.size(50, 10, 0, 100, 0.01); near('ounces', r.ounces, 5); near('lots', r.lots, 0.05); near('wild day rounds down', C.size(50, 20, 0, 100, 0.01).lots, 0.02, 1e-9); near('0.1 step', C.size(300, 10, 0, 100, 0.1).lots, 0.3, 1e-9);
r = C.size(50, 10, 0.5, 100, 0.01); near('never above risk', Math.max(0, r.loss - 50), 0, 1e-9);
r = C.odds(10, 20, 0.5, 0.4); near('no skill', r.noSkill, 1 / 3); near('break-even', r.breakEven, 0.35, 1e-9); near('average', r.average, 1.5, 1e-9); near('tight stop', C.odds(2, 4, 0.5, 0).breakEven, 0.4167, 1e-3);
r = C.odds(10, 20, 0.5, C.odds(10, 20, 0.5, 0).breakEven); near('zero at break-even', r.average, 0, 1e-9);
r = C.levels(2040, 2000, 2030); near('mid', r.mid, 2020); near('pivot', r.pivot, 2023.33); near('r1', r.r1, 2046.67); near('s1', r.s1, 2006.67);
r = C.range(18, 30); near('range low', r.low, 0.42); near('range high', r.high, 0.75);
const ist = d => d.toLocaleTimeString('en-GB', { timeZone: 'Asia/Kolkata', hour: '2-digit', minute: '2-digit' });
const eq = (name, got, want) => { n++; if (got !== want) { bad++; console.log(`FAIL ${name}: got ${got}, expected ${want}`); } };
eq('London open winter', ist(C.zoned(2027, 1, 13, 8, 0, 'Europe/London')), '13:30'); eq('London open summer', ist(C.zoned(2027, 7, 13, 8, 0, 'Europe/London')), '12:30');
eq('US data winter', ist(C.zoned(2027, 1, 13, 8, 30, 'America/New_York')), '19:00'); eq('US data summer', ist(C.zoned(2027, 7, 14, 8, 30, 'America/New_York')), '18:00');
eq('mixed weeks: US has changed', ist(C.zoned(2027, 3, 16, 8, 30, 'America/New_York')), '18:00'); eq('mixed weeks: UK has not', ist(C.zoned(2027, 3, 16, 8, 0, 'Europe/London')), '13:30');
console.log(bad ? `${bad} of ${n} failed` : `PASS ${n} calculator checks`); process.exit(bad ? 1 : 0);
