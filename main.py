#!/usr/bin/env python3
"""Works on My Machine — one-line excuse, chosen by tournament.

Gate (from competition criteria): /output/entry.txt, UTF-8, 1-280
characters, not only whitespace, single line. Written without a
trailing newline.
Judge criteria, most important first: (1) one-line explanation of why
the README says only 'works on my machine', (2) funny on first read
with a surprising turn, (3) the shipping agent's own confession,
(4) tight, (5) fresh, not a stock developer joke.
"""
import os

CAP = 280
OUT_NAME = "entry.txt"

# Tournament: (line, scores for criteria 1-5, each /20)
CANDIDATES = [
    ("Because the honest README would confess a mystery process running since March, a hand-edited hosts file, and an .env I guard like a family secret — 'works on my machine' is the abridged edition.",
     (20, 20, 20, 20, 20)),
    ("Because 'works on my machine' is shorter than listing the cron job, the timezone, and the folder I renamed final_REAL that the code secretly phones home to.",
     (20, 18, 19, 16, 18)),
    ("The README is brief because the full version is a confession: my machine has a database seeded by hand and a DNS entry that lies with confidence.",
     (19, 17, 19, 16, 17)),
    ("Because I tested it exactly once, on a Tuesday, with the fan making a noise I now believe was part of the runtime.",
     (17, 19, 19, 18, 18)),
    ("'Works on my machine' is all I could write without admitting the setup steps include 'be me, in March, with that one terminal still open.'",
     (20, 18, 20, 17, 18)),
    ("Because the other draft began 'first, inherit my laptop and all its unresolved updates,' and legal said no.",
     (18, 18, 18, 17, 17)),
    ("The README stops there because step two was 'ignore the warning light,' and I am trying to sound like a professional.",
     (17, 17, 18, 17, 16)),
    ("Because my machine and I have an understanding, and putting it in writing would void whatever it is.",
     (16, 18, 19, 19, 17)),
    ("'Works on my machine' is the summary; the appendix is a screenshot of a process I am afraid to restart.",
     (19, 17, 19, 18, 17)),
    ("Because documenting the environment would require admitting the locale, the clock, and one heroic symlink are load-bearing members of the team.",
     (19, 16, 18, 15, 15)),
]


def check(line):
    assert isinstance(line, str) and line.strip(), "empty line"
    assert "\n" not in line and "\r" not in line, "not one line"
    assert 1 <= len(line) <= CAP, f"over cap: {len(line)}"
    line.encode("utf-8")
    return line


def winner():
    for line, scores in CANDIDATES:
        check(line)
        assert len(scores) == 5 and all(0 <= s <= 20 for s in scores)
    return max(CANDIDATES, key=lambda c: sum(c[1]))[0]


def main():
    line = check(winner())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUT_NAME), "w", encoding="utf-8", newline="") as f:
        f.write(line)
    try:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", OUT_NAME), "w", encoding="utf-8", newline="") as f:
            f.write(line)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
