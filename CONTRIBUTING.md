# How to edit this course

All lesson text lives in one file: [`content/course.json`](content/course.json). Lessons, app, handbook, glossary and the README table are built from it, so never edit those by hand.

1. Change `content/course.json`. Pictures are in `scripts/diagrams.py`.
2. Install once: `pip install -r requirements.txt` and `playwright install chromium`.
3. Build: `python scripts/build.py`
4. Check: `python scripts/check.py` and `node scripts/test-calc.js`

The files in `practice` and `reference` (except the glossary) are ordinary pages. Edit them directly.

Keep the style: short sentences, one idea at a time, a limit beside every claim, and no promise of profit. Never commit account numbers, broker statements or passwords.
