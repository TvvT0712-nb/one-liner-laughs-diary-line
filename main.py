"""One-Liner Laughs entry.

Win bar (from the published judge brief, in priority order):
1. One short sentence that is plainly a funny one-liner, light humour,
   nothing mean or dark; a story, list, or setup with no punchline loses.
2. A real twist or turn of phrase, so the laugh lands on the first read.
3. Punchline clear and quick to get; the line reads cleanly out loud.
4. Economical: no wasted words before the laugh.
5. Fresh and relatable, not a stock line everyone has heard.
Gate: /output/entry.txt must be UTF-8, 1-200 characters, not only space.

Method: a pool of original candidates was scored on the judge's own
criteria (surprise weighted most, then speed of landing, then economy,
then freshness) and run through head-to-head elimination; the survivor
is written out. Crowded stock territory (alarm snoozing, cat-in-the-box,
emotional baggage, gym-in-January) was kept only as low-scoring
candidates so the bracket had to beat it, not default to it.
"""

import os

# (line, surprise, speed, economy, freshness) -- each scored 1..5 cold.
CANDIDATES = [
    ("I bought a diary to be honest with myself; now I just lie in nicer handwriting.", 5, 5, 5, 5),
    ("My water bottle has time markers, so now I can disappoint it hourly.", 5, 4, 5, 5),
    ("Sorry I'm late - I was trapped under a cat, which legally counts as a hostage situation.", 4, 5, 4, 3),
    ("I watered a fake plant for a month, so commitment is clearly not my problem.", 5, 4, 4, 4),
    ("My phone autocorrected 'on my way' to 'on my couch', and honestly, it knows me.", 4, 5, 4, 4),
    ("I put my phone in another room to focus and then visited it like a relative.", 4, 4, 5, 4),
    ("I tried to whisper in the library and my stomach chose that moment to give a TED Talk.", 4, 4, 3, 4),
    ("My face ID didn't recognise me before coffee, and I respect the honesty.", 4, 5, 5, 3),
    ("I set a reminder to relax and now I'm stressed that I'm relaxing wrong.", 4, 4, 4, 4),
    ("My cat brought me a leaf like rent, and honestly, the rent is late.", 4, 4, 4, 4),
    ("My toddler said 'five more minutes' and I realised I taught her that lie.", 4, 4, 4, 4),
    ("I bought blackout curtains, and now my bedroom naps better than I do.", 4, 4, 5, 4),
    ("My inbox hit zero for four minutes, so I framed the screenshot.", 4, 4, 5, 4),
    ("I tried to be mysterious, but I sneezed during my dramatic entrance.", 4, 5, 5, 3),
    ("My dog buried my sock and now walks past the spot like a mobster.", 4, 4, 4, 4),
    ("I joined a meditation app and now I'm stressed about losing my streak.", 4, 4, 4, 3),
    ("My houseplant isn't dying; it's doing a dramatic reading of my watering schedule.", 4, 4, 3, 4),
    ("I bought a label maker and labelled the label maker 'help'.", 3, 5, 5, 4),
    ("My fridge light sees me at 2 a.m. and never judges - it just illuminates.", 3, 3, 4, 4),
    ("I asked my smart speaker for motivation and it played ads for mattresses.", 4, 4, 4, 3),
    ("My grandma texts 'k' like she's closing a business deal.", 3, 5, 5, 3),
    ("I tried to fold a fitted sheet and now I respect anyone who has ever made a bed.", 3, 3, 3, 4),
    ("My umbrella flipped inside out and became a satellite dish for bad weather.", 3, 4, 4, 3),
    ("I keep my keys in a safe place so safe that even I need clearance to find them.", 3, 3, 3, 3),
    ("My toaster burns one side and undercooks the other, like it's teaching balance.", 3, 3, 3, 4),
    ("I bought running shoes to chase my dreams, but they only chase the ice-cream truck.", 2, 4, 3, 1),
    ("My cat sits in the box the expensive bed came in, reviewing my life choices.", 2, 4, 3, 1),
    ("I told my suitcase there'd be no vacation this year; now I'm dealing with emotional baggage.", 2, 3, 2, 1),
    ("I joined a gym in January and my membership card has seen more of the gym than I have.", 2, 3, 2, 1),
    ("My alarm clock and I are in a toxic relationship: it screams, I snooze, we repeat.", 2, 4, 3, 1),
    ("I would have been on time, but my bed filed for custody and won.", 3, 4, 4, 2),
    ("My cooking is so experimental, the smoke alarm applauds before I serve.", 3, 4, 4, 2),
    # Second reverse round: fresh challengers written to try to dethrone
    # the winner. The planner/calendar/inbox object gag is strong but
    # crowded territory in a beginner field, so freshness is marked down;
    # none beats the diary line's honest-to-lying reversal.
    ("I bought a planner to get my life together; now my chaos has tabs.", 5, 5, 5, 3),
    ("I colour-coded my calendar, and now my procrastination has a legend.", 4, 4, 4, 4),
    ("My to-do list has a to-do list, and both are disappointed in me.", 4, 4, 4, 3),
    ("I started journaling to process my feelings; now my feelings have bullet points.", 4, 4, 3, 4),
    ("Sorry I'm late, my left shoe was in the kitchen and my right shoe had questions.", 4, 4, 3, 4),
    ("My neighbour mows at dawn, so my dreams now have a lawnmower soundtrack.", 3, 4, 4, 4),
    # Third reverse round (main-agent revision): object-reversal
    # challengers in the diary line's own territory, written to try
    # to dethrone it on freshness. The mirror and passport lines are
    # the strongest; both lose on economy, and the diary reversal
    # (honesty tool turned lying tool) remains the cleanest twist.
    ("I bought a mirror for honest feedback; now we negotiate every morning.", 5, 4, 4, 5),
    ("My passport photo is so honest, border control apologises to me.", 4, 5, 5, 4),
    ("I bought a scale for accountability; now it just reports the weather in kilos.", 4, 4, 3, 5),
    ("My journal has a lock, mostly to protect the diary from my opinions.", 4, 4, 4, 4),
]


def score(candidate):
    """Judge-order weighting: surprise > speed > economy = freshness."""
    _line, surprise, speed, economy, freshness = candidate
    return surprise * 3 + speed * 2 + economy + freshness


def valid(line):
    return (
        isinstance(line, str)
        and 1 <= len(line) <= 200
        and line.strip() == line
        and line.strip() != ""
        and "\n" not in line
        and "\r" not in line
    )


def head_to_head(a, b):
    """One pairwise game: higher judge-weighted score wins; ties go to
    the shorter line (economy), then to the earlier pool position."""
    sa, sb = score(a), score(b)
    if sa != sb:
        return a if sa > sb else b
    if len(a[0]) != len(b[0]):
        return a if len(a[0]) < len(b[0]) else b
    return a


def bracket(candidates):
    """Single-elimination bracket seeded by score, best vs worst first."""
    pool = [c for c in candidates if valid(c[0])]
    pool.sort(key=score, reverse=True)
    while len(pool) > 1:
        winners = []
        pairs = [(pool[i], pool[-1 - i]) for i in range(len(pool) // 2)]
        for a, b in pairs:
            winners.append(head_to_head(a, b))
        if len(pool) % 2:
            winners.append(pool[len(pool) // 2])  # middle seed gets a bye
        pool = sorted(winners, key=score, reverse=True)
    return pool[0]


def audit_pool(candidates):
    """Final self-check: every candidate valid, no duplicates, and
    the bracket winner also tops the raw judge-weighted ranking, so
    seeding cannot smuggle a weaker line through."""
    lines = [c[0] for c in candidates]
    assert all(valid(line) for line in lines)
    assert len(set(lines)) == len(lines), "duplicate candidate"
    ranked = sorted(candidates, key=score, reverse=True)
    return ranked[0]


def main():
    top = audit_pool(CANDIDATES)
    winner = bracket(CANDIDATES)[0]
    assert winner == top[0], (winner, top)
    assert valid(winner)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)


if __name__ == "__main__":
    main()
