// Pure calculations used by the app. Tested by scripts/test-calc.js.
const Calc = {
  basis(gcNow, spotNow, gcLevel) { const basis = gcNow - spotNow; return { basis, spot: gcLevel - basis }; },
  // risk and stop in dollars; stop and cost per ounce; step = smallest lot size the broker allows
  size(risk, stop, cost, ouncesPerLot, step) {
    const ounces = risk / (stop + cost), raw = ounces / ouncesPerLot, lots = Math.floor(raw / step + 1e-9) * step;
    return { ounces, raw, lots, loss: lots * ouncesPerLot * (stop + cost) };
  },
  odds(stop, target, cost, winRate) {
    const noSkill = stop / (stop + target), breakEven = (stop + cost) / (stop + target);
    return { noSkill, breakEven, average: winRate * target - (1 - winRate) * stop - cost };
  },
  levels(h, l, c) { const pivot = (h + l + c) / 3; return { mid: (h + l) / 2, pivot, r1: 2 * pivot - l, s1: 2 * pivot - h }; },
  // Wilson 95% range for a success rate
  range(k, n) { const z = 1.96, p = k / n, d = 1 + z * z / n, m = (p + z * z / (2 * n)) / d, w = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return { rate: p, low: Math.max(0, m - w), high: Math.min(1, m + w) }; },
  // The moment a wall clock in `zone` shows h:m on the given calendar day
  zoned(y, mo, d, h, m, zone) {
    const want = Date.UTC(y, mo - 1, d, h, m); let t = want;
    for (let i = 0; i < 3; i++) {
      const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: zone, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric' }).formatToParts(new Date(t)).map(x => [x.type, +x.value]));
      t += want - Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute);
    }
    return new Date(t);
  }
};
if (typeof module !== 'undefined') module.exports = Calc;
