"""Clause, Plainly: one whole visit, written as the entry text.

The program is deterministic and offline: it writes a single text
(1 to 1000 characters) to /output/entry.txt for the judge.
"""

import os

ENTRY = """Clause, Plainly — for people signing their first lease. $3 a clause.
FIRST PAGE: "Lease language, made simple! Confusing clauses in clear words, so you sign with confidence. Fast, friendly, affordable."
VISITOR, first look — 54/100: "A promise, not a page. No translated clause, nothing I send, nothing back. Show me the work."
PAGE NOW: "Send one clause. Get back what it means in plain words, plus the one question to ask before signing. Example, invented to show the shape — you send: 'Lessee shall indemnify the lessor for all losses arising from occupancy.' You get: 'If anything is damaged while you live there, you pay, even if it was not your fault. Ask: can this say \\"caused by me\\"?'
$3 a clause, same day. Already fair? We say so, and charge nothing."
VISITOR, last word — 89/100, stays: "Now the work stands before the promise: what I give, what returns, an example that admits it is one. I would hand it the clause I fear most."
First job: one clause, translated, question included."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
