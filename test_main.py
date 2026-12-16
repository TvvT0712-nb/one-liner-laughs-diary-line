"""Checks for the revised One-Liner Laughs entry."""

import unittest

from main import POOL, acceptable, audit, duel, eliminate, judge_score

CHAMPION = (
    "I bought a diary to be honest with myself; "
    "now I just lie in nicer handwriting."
)


class ChampionTests(unittest.TestCase):
    def test_champion_is_the_diary_line(self):
        self.assertEqual(audit(POOL), CHAMPION)
        self.assertEqual(eliminate(POOL)[0], CHAMPION)

    def test_champion_format(self):
        self.assertTrue(acceptable(CHAMPION))
        self.assertLessEqual(len(CHAMPION), 200)
        self.assertTrue(CHAMPION.endswith("."))
        self.assertEqual(CHAMPION.count("."), 1)

    def test_pool_is_clean(self):
        texts = [row[0] for row in POOL]
        self.assertEqual(len(texts), len(set(texts)))
        for text in texts:
            self.assertTrue(acceptable(text), text)

    def test_champion_beats_every_rival(self):
        champion = max(POOL, key=judge_score)
        self.assertEqual(champion[0], CHAMPION)
        for rival in POOL:
            if rival is not champion:
                self.assertIs(duel(champion, rival), champion)
                self.assertGreater(judge_score(champion),
                                   judge_score(rival))

    def test_gate_rejects_bad_text(self):
        for bad in ("", "   ", "two\nlines", "x" * 201, " padded "):
            self.assertFalse(acceptable(bad), repr(bad))


if __name__ == "__main__":
    unittest.main()
