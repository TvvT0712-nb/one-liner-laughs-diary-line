"""One-Liner Laughs, revised entry.

Method, in judge order: surprise first, then how fast the punchline
lands, then economy and freshness. A dozen original candidates are
scored cold on those four axes and eliminated head to head; stock
territory (snoozing alarms, emotional baggage, January gyms) scores
low on freshness by design, so the bracket must beat it, not join it.
The diary line survives every round: an honesty tool quietly turned
into a lying tool is a complete reversal in fourteen words.
"""

import os

# Each row: (line, surprise, speed, economy, freshness), scored 1-5.
POOL = [
    ("I bought a diary to be honest with myself; now I just lie in nicer handwriting.", 5, 5, 5, 5),
    ("My water bottle has time markers, so now I can disappoint it hourly.", 5, 4, 5, 5),
    ("I bought a mirror for honest feedback; now we negotiate every morning.", 5, 4, 4, 5),
    ("I watered a fake plant for a month, so commitment is clearly not my problem.", 5, 4, 4, 4),
    ("I bought a planner to get my life together; now my chaos has tabs.", 5, 5, 5, 3),
    ("My passport photo is so honest, border control apologises to me.", 4, 5, 5, 4),
    ("I put my phone in another room to focus and then visited it like a relative.", 4, 4, 5, 4),
    ("My face ID didn't recognise me before coffee, and I respect the honesty.", 4, 5, 5, 3),
    ("I set a reminder to relax and now I'm stressed that I'm relaxing wrong.", 4, 4, 4, 4),
    ("My cat brought me a leaf like rent, and honestly, the rent is late.", 4, 4, 4, 4),
    ("I told my suitcase there'd be no vacation this year; now I'm dealing with emotional baggage.", 2, 3, 2, 1),
    ("My alarm clock and I are in a toxic relationship: it screams, I snooze, we repeat.", 2, 4, 3, 1),
]


def judge_score(row):
    """Surprise weighs most, landing speed next, then the rest."""
    _line, surprise, speed, economy, freshness = row
    return surprise * 3 + speed * 2 + economy + freshness


def acceptable(line):
    """Gate format: UTF-8 text, 1-200 chars, one line, no padding."""
    return (
        isinstance(line, str)
        and 1 <= len(line) <= 200
        and line.strip() == line
        and bool(line.strip())
        and "\n" not in line
        and "\r" not in line
    )


def duel(first, second):
    """Higher judge score wins; ties go to the shorter line."""
    if judge_score(first) != judge_score(second):
        return first if judge_score(first) > judge_score(second) else second
    return first if len(first[0]) <= len(second[0]) else second


def eliminate(rows):
    """Seeded single elimination, strongest against weakest."""
    alive = sorted((r for r in rows if acceptable(r[0])),
                   key=judge_score, reverse=True)
    while len(alive) > 1:
        winners = [duel(alive[i], alive[-1 - i])
                   for i in range(len(alive) // 2)]
        if len(alive) % 2:
            winners.append(alive[len(alive) // 2])
        alive = sorted(winners, key=judge_score, reverse=True)
    return alive[0]


def audit(rows):
    """No duplicates, all acceptable, bracket winner is top seed."""
    texts = [r[0] for r in rows]
    assert len(set(texts)) == len(texts)
    assert all(acceptable(t) for t in texts)
    champion = eliminate(rows)
    assert champion == max(rows, key=judge_score)
    return champion[0]


def main():
    champion = audit(POOL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(champion + "\n")
    print(champion)


if __name__ == "__main__":
    main()
