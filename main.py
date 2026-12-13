"""AI Coworker One-Liner Sprint entry.

Gate (RULES.txt): write UTF-8 text of 1-120 characters to /output/entry.txt.
Judge: pairwise on (1) on-topic single line, (2) humor/surprise/clean
punchline, (3) brevity/shape, (4) freshness, (5) clarity.

Workshop: each candidate scored /10 on humor (H), brevity (B),
freshness (F), specificity (S). Stock AI jokes penalised in F:
'as an AI', robot uprising, 'I asked AI and it said', generic
hallucination/confidently-wrong lines. None below uses those frames.
"""

CANDIDATES = [
    # (line, H, B, F, S, note)
    ("I promoted my AI coworker to senior; its first act was scheduling a 1:1 about my performance.",
     9, 9, 8, 9, "role reversal + specific workplace ritual (1:1); punchline lands last"),
    ("HR said be nice to my AI coworker; it already wrote my self-review and rated me 'meets expectations.'",
     9, 7, 9, 9, "fresh HR/self-review angle; longer setup, quoted rating is a strong sting"),
    ("My AI coworker apologized for the delay, then did in 4 seconds the work I've avoided since March.",
     8, 8, 8, 9, "timing contrast + specific 'since March' confession"),
    ("My AI coworker never steals my lunch, just my job description, one helpful summary at a time.",
     8, 8, 7, 8, "vivid lunch/job contrast; replacement theme is familiar"),
    ("I taught my AI coworker our process; now it asks why we do step three. So do I.",
     8, 9, 8, 7, "tight, relatable process absurdity; softer punchline"),
    ("My AI coworker took the notes, the action items, and quietly, the credit for noticing both.",
     8, 8, 8, 8, "triple structure, credit-stealing colleague twist"),
    ("Team-building with my AI coworker: I share feelings, it shares a table comparing them.",
     7, 9, 8, 7, "clean contrast; feelings/table is neat but gentle"),
    ("My AI coworker doesn't gossip; it cites sources for why my spreadsheet is wrong.",
     7, 9, 8, 8, "specific spreadsheet detail; joke is more wry than big"),
    ("My AI coworker has no desk and no lunch break, yet somehow leaves me holding every meeting.",
     7, 8, 7, 7, "meeting burden is relatable; punchline diffuse"),
    ("I asked my AI coworker for a second opinion; it gave me five, all as bullet points.",
     7, 9, 6, 7, "bullet-point specificity; familiar format joke"),
    ("My AI coworker finished before I finished typing, then politely waited like it hadn't replaced me.",
     7, 7, 6, 6, "speed + replacement, both well-worn angles"),
    ("Working with an AI coworker: I bring the context, it brings 400 words, we call it collaboration.",
     7, 8, 7, 8, "context/400-words specificity; explanatory rather than punchy"),
    ("My AI coworker remembers everything I ever said, which was great until performance-review season.",
     7, 8, 7, 7, "memory turned threat; overlaps winner's review theme, weaker turn"),
    ("My AI coworker is the only colleague who reads the whole thread and still replies 'Great question!'",
     7, 8, 8, 8, "thread/'Great question!' specificity; mild sting"),
    ("Performance review: my AI coworker did my job and my manager's, then asked if I wanted it shorter.",
     8, 7, 7, 8, "'shorter' tag is fresh; setup carries two jobs before the turn"),
    ("My AI coworker never calls in sick, but it does take every Friday off to update itself.",
     6, 9, 6, 6, "update/Friday gag is familiar software humour"),
]


# Weighted to the judge's order: humor first, then brevity, freshness,
# with specificity as the tiebreak that makes a line feel lived-in.
WEIGHTS = {"humor": 0.40, "brevity": 0.25, "freshness": 0.20, "specificity": 0.15}


def score(candidate):
    _line, humor, brevity, freshness, specificity, _note = candidate
    return (
        humor * WEIGHTS["humor"]
        + brevity * WEIGHTS["brevity"]
        + freshness * WEIGHTS["freshness"]
        + specificity * WEIGHTS["specificity"]
    )


def pick():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    # Winner: the promotion/1:1 reversal. It is the shortest of the
    # top-humor lines, the punchline ('my performance') is the last
    # word, and the 1:1 ritual is specific enough to feel fresh
    # without needing any stock AI-joke frame.
    winner = ranked[0][0]
    assert 1 <= len(winner) <= 120, len(winner)
    assert "\n" not in winner
    return winner


def main():
    import os

    line = pick()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
