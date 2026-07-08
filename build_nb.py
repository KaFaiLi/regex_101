import json
import textwrap

cells = []
def md(s): cells.append({"cell_type":"markdown","metadata":{},"source":s})
def code(s): cells.append({"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":s})

# ---------- Header ----------
md("""# Pattern Recognition — Regex for Auditors

*Find what shouldn't be there, faster.*

This is the notebook edition of the regex training. It runs entirely in **Python** —
no browser JavaScript, so it works even when a corporate network blocks the HTML
playground. Run each code cell with **Shift+Enter**.

> **CHALLENGES CLEARED:** track your own — there are **11** exhibits below.""")

# ---------- Part 1 ----------
md("""## Part 1 — What is regex?

### The idea in one sentence

**Regex (regular expressions)** is a way of describing a *pattern* of text instead of one
exact piece of text. Normal search says "find this exact word." Regex says "find anything
that looks like this shape" — a code that starts with three letters and four digits, an
email address, a date, an amount just under a threshold — no matter what the specific
characters are.

Think of it like a mad-lib template instead of a fixed sentence. If you tell a colleague
"find INV-04821," they can only find that one invoice. If you tell them "find anything that
starts with INV, a dash, and 4 to 6 digits," they can find every matching invoice in the
file — valid or malformed — without you listing every possible number.

Concretely, a regex pattern is a short string made of literal characters (letters you want
matched exactly) mixed with special symbols that mean things like "a digit," "one or more of
these," or "either this or that." You write the pattern once, and it gets checked against
your text — line by line, or across a whole document — flagging every spot that fits the shape.

**A quick example:** the pattern `\\d{4}-\\d{2}-\\d{2}` means "4 digits, a dash, 2 digits, a
dash, 2 digits" — which matches any date written as `2026-03-14`, regardless of the actual
date. Swap the digits and it still matches. That's the whole idea: describe the shape, not
the specific value.

### Why this matters for you

Every audit involves scanning text you didn't write, looking for patterns: invoice numbers
that don't follow the sequence, emails from outside the approved domain, dates that fall on a
weekend, amounts just under an approval threshold. You already do this by eye, or with Excel's
*Find* and a lot of patience.

Regex turns that manual scanning into one line of logic that checks every row instantly. It
works inside Excel (with helper tools), Google Sheets, Python, SQL, your text editor, and even
the "Find" box in most PDF readers with regex mode enabled.""")

# ---------- Part 2 ----------
md("""## Part 2 — The playground

The HTML version highlighted matches live as you typed. Here, the helper `show_matches()`
does the same thing: it wraps every match in `» ... «` and prints the count. Run the
setup cell once, then edit the pattern in the cell below it and re-run.""")

code('''import re

def show_matches(pattern, text, flags=0):
    """Print text with every match wrapped in »...«. The Python stand-in for the
    live JS playground. `flags` example: re.IGNORECASE | re.MULTILINE."""
    try:
        rx = re.compile(pattern, flags)
    except re.error as e:
        print("Regex error:", e)
        return
    # ANSI reverse-video + bold: Jupyter renders it, and reverse video swaps fg/bg
    # so it stays readable in both light and dark themes.
    HL, RESET = "\\033[1;7m", "\\033[0m"
    highlighted = rx.sub(lambda m: HL + m.group(0) + RESET, text)
    n = len(rx.findall(text))
    print(highlighted)
    print("\\n[{} match(es)]".format(n))

def matches_of(pattern, text, flags=0):
    """All full matches, like JS text.match(/.../g). Ignores capture groups so it works
    even when your pattern has ( ) or a backreference."""
    return [m.group(0) for m in re.finditer(pattern, text, flags)]

def check(pattern, test, text=None):
    """Run a challenge's test against your pattern, print pass/fail, and — right or
    wrong — show what the pattern actually matched so you can learn from the result."""
    try:
        ok = test(pattern)
    except re.error as e:
        print("✗ Regex error:", e)
        return
    print("✓ Confirmed — pattern matches the exhibit correctly." if ok
          else "✗ Not quite — that pattern doesn't isolate the right matches. Try the hint.")
    if text is not None and pattern:
        print("\\n— what your pattern matched —")
        show_matches(pattern, text)

print("Helpers ready.")''')

code('''sample = """Invoice INV-04821 approved by j.tan@vendorco.com on 2026-03-14.
Invoice INV-9 flagged — missing digits, possible entry error.
Payment REF00234 sent to acct ending 7743, amount $4,999.00.
Duplicate check: INV-04821 appears again in batch export, same amount $4,999.00.
Contact: a.wu@internal-corp.com, external reviewer: bob@gmail.com
Approved 2026-03-16 (Saturday) — outside normal business days."""

# Edit this pattern and re-run. Try  \\d{3}-\\d{4}  or  \\d{4}-\\d{2}-\\d{2}
show_matches(r"INV-\\d{4,6}", sample)''')

# ---------- Part 3 cheat sheet ----------
md("""## Part 3 — Cheat sheet

### The symbols that cover most everyday patterns

| Pattern | Means | Worked example |
|---|---|---|
| `\\d` | a single digit | `\\d{4}` → any 4-digit code |
| `\\w` | letter, digit, or underscore | `\\w+` → a whole word/ID |
| `\\s` | whitespace (space, tab) | `\\d+\\s\\d+` → digits split by a space |
| `.` | any character | use sparingly — very broad |
| `*` | 0 or more of the previous | `INV-*\\d` → optional dash |
| `+` | 1 or more of the previous | `\\d+` → one or more digits |
| `?` | 0 or 1 (optional) | `colou?r` |
| `{n,m}` | between n and m repeats | `\\d{4,6}` → 4 to 6 digit code |
| `[abc]` | any one of these characters | `[A-Z]{2}` → two capital letters |
| `^` `$` | start / end of line | `^INV` → line must start with INV |
| `\\|` | OR | `gmail\\.com\\|yahoo\\.com` |
| `( )` | group / capture | `(\\d{4})-(\\d{2})-(\\d{2})` → date parts |
| `\\b` | word boundary | `\\bcash\\b` → whole word only |
| `\\.` | a literal dot (escaped) | `4\\.99` → the text "4.99", not "4x99" |
| `*?` `+?` | lazy — as few as possible | `\\[.*?\\]` → each [tag] on its own |
| `\\1` | repeat of group 1 (backreference) | `(\\w+)\\s\\1` → a doubled word |
| `(?=…)` | positive lookahead — must be followed by | `\\d+(?=\\.\\d{2})` → digits before a ".00" cents part |

### Less common, still worth knowing

| Pattern | Means | Worked example |
|---|---|---|
| `\\D` `\\W` `\\S` | the opposite of `\\d \\w \\s` — non-digit, non-word, non-space | `\\D` → any character that isn't a digit |
| `[^…]` | any character *except* these | `[^0-9]` → anything that isn't 0–9 |
| `a-z A-Z 0-9` | a range inside `[ ]` | `[A-Za-z]` → any single letter |
| `{n}` `{n,}` | exactly n / n-or-more repeats | `\\d{3}` → exactly 3 digits |
| `(?!…)` | negative lookahead — must *not* be followed by | `@(?!internal-corp\\.com)` → an outside domain |
| `(?<=…)` `(?<!…)` | lookbehind — must / must not be preceded by | `(?<=\\$)\\d+` → digits right after a $ |
| `(?:…)` | group without capturing it | `(?:INV\\|REF)-\\d+` → prefix, no capture group |
| `\\t` `\\n` | a tab / a newline, literally | `\\t` → a tab character |

**Two traps that catch everyone.**
(1) **Escaping** — a bare `.` means "any character," so `4.99` also matches "4X99". Put a
backslash in front of any symbol you want taken literally: `\\.`, `\\$`, `\\(`.
(2) **Greedy vs lazy** — `*`, `+`, and `{n,}` grab as much as they can, so `\\[.*\\]`
across `[A] [B]` matches the whole span in one go. Add `?` to make the quantifier lazy
(`.*?`) and it stops at the first close.

> **Python note:** in Python, always write patterns as *raw strings* — `r"\\d+"` — so the
> backslashes reach the regex engine untouched. One difference from the HTML/JavaScript version:
> Python **lookbehind** `(?<=…)` must be fixed-width (`(?<=\\$)` is fine, `(?<=\\$+)` is not).""")

# ---------- Part 4 challenges ----------
md("""## Part 4 — Solve the case

Each exhibit is a real-world-flavored testing scenario. Write your pattern in the marked cell
(as a raw string, e.g. `r"INV-\\d+"`) and run it. The `check()` call tells you if it isolates
exactly the right matches. Use the playground above to experiment with live highlighting first.

Each exhibit has a **hint** and a **reference answer** — both are in the same cell, commented
out. Uncomment to reveal.""")

challenges = [
    dict(ex="EXHIBIT B-1", diff="WARM-UP", title="Find every invoice number",
         prompt="This batch mixes valid invoice numbers (format INV- followed by 4 to 6 digits) with a malformed one. Write a pattern that matches only the valid ones.",
         sample="""INV-04821 approved
INV-9 flagged for review — malformed
INV-123456 approved
INV-00042 approved
REF-04821 is not an invoice, ignore""",
         test='''    m = matches_of(pat, text)
    expected = ["INV-04821", "INV-123456", "INV-00042"]
    return len(m) == len(expected) and all(e in m for e in expected)''',
         hint="You need INV-, then a digit count between 4 and 6. Try \\\\d{4,6}.",
         ans=r"INV-\d{4,6}",
         expl="The literal INV- pins the prefix, then \\d{4,6} demands 4 to 6 digits. Design: the count bound is the whole exercise — a lazy \\d+ would accept INV-9, and the fixed INV- prefix drops REF-04821. Bounding the repeat is how you reject the malformed short one."),

    dict(ex="EXHIBIT B-2", diff="WARM-UP", title="Flag external email addresses",
         prompt="Approvals should only come from @internal-corp.com. Write a pattern that matches any email NOT on that domain (i.e. matches the suspicious ones: gmail, yahoo, vendorco, etc).",
         sample="""a.wu@internal-corp.com
bob@gmail.com
j.tan@vendorco.com
c.lee@internal-corp.com
finance@yahoo.com""",
         test='''    flagged = [l for l in text.split("\\n") if re.search(pat, l)]
    expected = ["bob@gmail.com", "j.tan@vendorco.com", "finance@yahoo.com"]
    return len(flagged) == len(expected) and all(e in flagged for e in expected)''',
         hint="You can't easily say \\\"not this domain\\\" with a simple pattern \\u2014 instead, match emails whose domain is NOT internal-corp.com with a negative lookahead: @(?!internal-corp\\\\.com). Easier legit answer if you haven't covered lookaheads: @(gmail|yahoo|vendorco)\\\\.com",
         ans=r"@(?!internal-corp\.com)",
         expl="A negative lookahead: match the @ only when it is NOT followed by the approved domain. Design: instead of listing every bad provider, invert the whitelist — one rule flags anything off-domain and keeps working when a new external sender shows up. The \\. is escaped so the dot stays literal, not 'any character'."),

    dict(ex="EXHIBIT B-3", diff="WARM-UP", title="Anchor the whole ID",
         prompt="Employee IDs must be EMP followed by exactly 5 digits — nothing before or after on the line. Flag only the lines that are a valid ID and nothing else.",
         sample="""EMP12345
EMP123456
EMP4821
EMP00042
XEMP12345""",
         test='''    flagged = [l for l in text.split("\\n") if re.search(pat, l)]
    expected = ["EMP12345", "EMP00042"]
    return len(flagged) == len(expected) and all(e in flagged for e in expected)''',
         hint="Bare EMP\\\\d{5} still matches inside EMP123456 and XEMP12345. Lock both ends with anchors: ^EMP\\\\d{5}$",
         ans=r"^EMP\d{5}$",
         expl="^ and $ anchor the match to the start and end of the line, so the line must be exactly EMP plus 5 digits and nothing else. Design: the anchors are the whole point — bare EMP\\d{5} still matches inside EMP123456 and XEMP12345. $ rejects the 6-digit line; ^ rejects the X prefix."),

    dict(ex="EXHIBIT C-1", diff="CORE", title="Weekend posting detector",
         prompt="Journal entries should post Mon–Fri. Below are dates already labeled with their weekday in parentheses. Match only the lines labeled Saturday or Sunday.",
         sample="""2026-03-16 (Saturday) — review needed
2026-03-17 (Sunday) — review needed
2026-03-18 (Monday) — normal
2026-03-19 (Tuesday) — normal""",
         test='''    flagged = [l for l in text.split("\\n") if re.search(pat, l)]
    return len(flagged) == 2 and all("Saturday" in l or "Sunday" in l for l in flagged)''',
         hint="Use the OR symbol | inside a group: (Saturday|Sunday)",
         ans=r"Saturday|Sunday",
         expl="Alternation with | matches either weekend word. Design: the weekday labels are already spelled out in the text, so a plain literal OR is enough — no need to compute the day from the date. Match the evidence that is already there rather than re-deriving it."),

    dict(ex="EXHIBIT C-2", diff="CORE", title="Just-under-the-threshold amounts",
         prompt="Approval requires a second signature above $5,000. Find every dollar amount from $4,900.00 to $4,999.99 — the \"just under the limit\" zone often used to dodge review. Assume all amounts here are already in that $4,9xx.xx range or clearly outside it.",
         sample="""$4,999.00 — flagged range
$4,912.50 — flagged range
$3,200.00 — not in range
$5,001.00 — not in range
$4,950.75 — flagged range""",
         test='''    m = matches_of(pat, text)
    return len(m) == 3 and all(x.startswith("$4,9") for x in m)''',
         hint="Anchor on the literal prefix $4,9 then allow any two digits and cents: \\\\$4,9\\\\d{2}\\\\.\\\\d{2}",
         ans=r"\$4,9\d{2}\.\d{2}",
         expl="The literal $4,9 prefix pins the just-under-5000 band, \\d{2} fills the last two dollar digits, and \\.\\d{2} takes the cents. Design: $ and . are escaped so they are literal, not regex metacharacters. Hard-coding 4,9 is what scopes the search to the $4,900–4,999.99 dodge zone instead of any amount."),

    dict(ex="EXHIBIT C-3", diff="CORE", title="Spot the card numbers",
         prompt="Card numbers appear as four groups of four digits, split by spaces or dashes. Extract every card number — and nothing else — from the mixed text below.",
         sample="""Card on file: 4111 1111 1111 1111 (Visa)
Backup card: 5500-0000-0000-0004 (MC)
Desk phone 555 1234, ext 4821
Batch ref 1234 5678""",
         test='''    m = matches_of(pat, text)
    expected = ["4111 1111 1111 1111", "5500-0000-0000-0004"]
    return len(m) == len(expected) and all(e in m for e in expected)''',
         hint="Four blocks of four digits joined by a space OR a dash. Put both separators in a character class: \\\\d{4}[ -]\\\\d{4}[ -]\\\\d{4}[ -]\\\\d{4}",
         ans=r"\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}",
         expl="Four blocks of four digits, each pair joined by a separator. Design: the [ -] character class accepts a space OR a dash in the same slot, so the Visa (spaces) and Mastercard (dashes) formats both match with one pattern. The rigid four-block shape is what rejects the phone number and the short batch ref."),

    dict(ex="EXHIBIT D-1", diff="ADVANCED", title="Duplicate payment fingerprint",
         prompt="Extract just the amount from each line so you could compare them for duplicates in a spreadsheet. Write a pattern that matches the dollar figure, e.g. \"$4,999.00\" out of the full line.",
         sample="""Payment to Acme Corp, amount $4,999.00, ref 88213
Payment to Acme Corp, amount $4,999.00, ref 90144
Payment to Beta LLC, amount $1,250.00, ref 88214""",
         test='''    first = "Payment to Acme Corp, amount $4,999.00, ref 88213"
    m = re.search(pat, first)
    return bool(m and "4,999.00" in m.group(0))''',
         hint="Match a $, then digits and commas, then a dot and two cents: \\\\$[\\\\d,]+\\\\.\\\\d{2}",
         ans=r"\$[\d,]+\.\d{2}",
         expl="[\\d,]+ matches a run of digits and commas together — the thousands separator lives inside the class — then \\.\\d{2} takes the cents. Design: putting , in the character class lets one token span 4,999 without special-casing the comma, so the amount comes out clean for a duplicate comparison in a spreadsheet."),

    dict(ex="EXHIBIT D-2", diff="ADVANCED", title="Whole word only — avoid false positives",
         prompt="You're searching for the word \"cash\" as a standalone term (cash payment, cash advance) — but NOT as part of \"cashier\" or \"petty-cashbox\". Match only the standalone word.",
         sample="""Cash payment received, $200.
The cashier processed the refund.
Petty-cashbox reconciled.
Employee requested a cash advance.""",
         test='''    flagged = [l for l in text.split("\\n") if re.search(pat, l, re.IGNORECASE)]
    return (len(flagged) == 2
            and any("Cash payment" in l for l in flagged)
            and any("cash advance" in l for l in flagged))''',
         hint="Wrap the word in word boundaries: \\\\bcash\\\\b (the check already adds the ignore-case flag, so \\\"Cash\\\" is caught too)",
         ans=r"\bcash\b",
         expl="Word boundaries on both sides isolate cash as a standalone word. Design: \\b is a zero-width assertion — it matches the edge between a word character and a non-word character without consuming anything. That edge does not exist after cash in cashier or cashbox, so those fail. The check adds the IGNORECASE flag so Cash is caught too."),

    dict(ex="EXHIBIT D-3", diff="ADVANCED", title="Greedy trap",
         prompt="Each bracketed tag is one invoice reference. Extract each [INV-...] tag separately. A greedy pattern swallows everything from the first [ to the last ] as one match — capture each tag on its own instead.",
         sample="""Batch: [INV-04821] [INV-99999] flagged as duplicate""",
         test='''    m = matches_of(pat, text)
    expected = ["[INV-04821]", "[INV-99999]"]
    return len(m) == len(expected) and all(e in m for e in expected)''',
         hint="\\\\[.*\\\\] is greedy \\u2014 it grabs one giant match from the first bracket to the last. Make the quantifier lazy with ?: \\\\[.*?\\\\]",
         ans=r"\[.*?\]",
         expl="Escaped brackets with a lazy .*? between them. Design: the ? makes the star lazy, so each match stops at the first ] it can. A greedy \\[.*\\] would run from the first [ to the last ] and swallow both tags as one span. Lazy quantifier = each tag captured on its own."),

    dict(ex="EXHIBIT D-4", diff="ADVANCED", title="Doubled-word entry error",
         prompt="A copy-paste slip has duplicated a word back-to-back on some lines (\"was was\"). Use a backreference to catch any word immediately repeated. Match the doubled pair.",
         sample="""Payment was was approved on time.
Invoice paid paid in full.
Totals reconciled correctly.""",
         test='''    m = matches_of(pat, text)
    return (len(m) == 2
            and any(re.search(r"was\\s+was", x) for x in m)
            and any(re.search(r"paid\\s+paid", x) for x in m))''',
         hint="Capture a word in a group, then require the same text again with a backreference: \\\\b(\\\\w+)\\\\s+\\\\1\\\\b",
         ans=r"\b(\w+)\s+\1\b",
         expl="Capture a word in group 1, then \\1 requires the exact same text again after whitespace. Design: a backreference matches by value, not by pattern, so it catches any doubled word — was was, paid paid — without you listing them. The \\b boundaries keep it to whole-word repeats, not fragments inside longer words."),

    dict(ex="EXHIBIT E-1", diff="BONUS — LIFE OUTSIDE WORK", title="Clean your own inbox",
         prompt="Personal use case: match any line that looks like a subscription charge notice, i.e. contains a dollar amount preceded by the word \"charged\" or \"billed\".",
         sample="""Your card was charged $14.99 for Streamflix.
Reminder: rent is due Friday.
You were billed $9.99 for CloudStorage Plus.
Meeting moved to 3pm.""",
         test='''    flagged = [l for l in text.split("\\n") if re.search(pat, l)]
    return len(flagged) == 2''',
         hint="Both lines say the word (charged/billed) before the amount \\u2014 try: (charged|billed).*\\\\$\\\\d+\\\\.\\\\d{2}",
         ans=r"(charged|billed).*\$\d+\.\d{2}",
         expl="Alternation picks the trigger word, then .* bridges to a dollar amount. Design: the line must have BOTH a billing verb (charged/billed) AND a $ figure, so plain reminders with no money do not match. .* allows any text between the word and the amount, which is why both orderings still hit."),
]

for c in challenges:
    md("### {ex} — {title}\n\n*{diff}*\n\n{prompt}".format(**c))
    sample_literal = repr(c["sample"])
    # build code cell
    body = 'text = {sample}\n\n'.format(sample=sample_literal)
    body += 'your_pattern = r""   # <-- write your pattern here\n\n'
    body += 'def _test(pat):\n{test}\n\n'.format(test=c["test"])
    body += 'check(your_pattern, _test, text)\n\n'
    body += '# --- stuck? ---\n'
    body += '# HINT:   {hint}\n'.format(hint=c["hint"])
    body += '# ANSWER: your_pattern = {ans}\n'.format(ans=repr(c["ans"]))
    body += '#\n'
    for line in textwrap.wrap('WHY IT WORKS: ' + c["expl"], 88):
        body += '# {}\n'.format(line)
    code(body)

md("*End of exhibits. Compare notes with the group.*")

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    },
    "nbformat": 4,
    "nbformat_minor": 4,
}

out = r"P:\Alan\Github\regex_101\regex_training.ipynb"
with open(out, "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
print("wrote", out, "cells:", len(cells))
