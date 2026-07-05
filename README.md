# Pattern Recognition — Regex for Auditors

A short, self-contained course that teaches regular expressions to **auditors**. Every
example is framed around real audit work — invoice numbers that break the sequence, emails
from outside the approved domain, journal entries posted on a weekend, amounts parked just
under an approval threshold, duplicate payments — so the patterns read like something you'd
actually search for, not `foo`/`bar`.

The course runs from *"what is regex"* through a live tester, a cheat sheet, and 11 graded
challenges (WARM-UP → CORE → ADVANCED → BONUS).

## Two editions, same course

| File | Use it when | How to run |
|---|---|---|
| `regex_training.html` | You have a normal browser | Open the file — no build, no install |
| `regex_training.ipynb` | Your network blocks the HTML's inline JavaScript | Open in Jupyter and run the cells |

Both cover the same material: the same explanations, the same two cheat-sheet tables, and the
same 11 challenges with identical sample data.

- **HTML** highlights matches live in the browser as you type, and checks each challenge in
  JavaScript.
- **Notebook** does the same in Python: a `show_matches()` helper prints your matches wrapped
  in `» «`, and each challenge has a `check()` cell that tells you whether your pattern
  isolates exactly the right matches. Write patterns as raw strings, e.g. `r"INV-\d{4,6}"`.

## What's inside

1. **What is regex** — the idea in one sentence, and why it matters for audit work.
2. **Live tester** — type a pattern, see matches highlight against editable sample text.
3. **Cheat sheet** — the common symbols that cover most everyday patterns, plus a second
   table of less common but useful ones (negated classes, lookbehind, non-capturing groups),
   and the two traps that catch everyone: escaping and greedy-vs-lazy.
4. **Challenges** — 11 exhibits. Each gives a scenario, sample text, a hint, and a reference
   answer. Write a pattern, check it, move on.

## Files

- `regex_training.html` — the browser edition (everything inline: CSS, JS, content).
- `regex_training.ipynb` — the Jupyter edition.
- `build_nb.py` — generates the notebook (`python build_nb.py`). Edit content here and
  regenerate rather than hand-editing the `.ipynb` JSON.
- `CLAUDE.md` — notes for extending the course (how a challenge is structured, how to add one).

## Adding to the course

The main way to enrich the training is to add a challenge. See `CLAUDE.md` for the exact
shape of a challenge and the contract its check function must satisfy — and remember to keep
the HTML and the notebook in sync.
