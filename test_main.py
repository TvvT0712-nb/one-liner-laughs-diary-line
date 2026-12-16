import unittest

from main import CANDIDATES, bracket, head_to_head, score, valid

WINNER = "I bought a diary to be honest with myself; now I just lie in nicer handwriting."


class TestEntry(unittest.TestCase):
    def test_winner_is_diary_line(self):
        self.assertEqual(bracket(CANDIDATES)[0], WINNER)

    def test_winner_format(self):
        self.assertTrue(valid(WINNER))
        self.assertLessEqual(len(WINNER), 200)
        self.assertNotIn("\n", WINNER)
        # Single sentence: one terminal full stop, no other sentence ends.
        self.assertTrue(WINNER.endswith("."))
        self.assertEqual(WINNER.count("."), 1)

    def test_all_candidates_valid_and_unique(self):
        lines = [c[0] for c in CANDIDATES]
        self.assertEqual(len(lines), len(set(lines)))
        self.assertGreaterEqual(len(lines), 38)
        for line in lines:
            self.assertTrue(valid(line), line)

    def test_winner_outscores_every_rival_head_to_head(self):
        winner = max(CANDIDATES, key=score)
        self.assertEqual(winner[0], WINNER)
        for rival in CANDIDATES:
            if rival is not winner:
                self.assertIs(head_to_head(winner, rival), winner)
                self.assertGreater(score(winner), score(rival))

    def test_runner_up_is_water_bottle(self):
        ranked = sorted(CANDIDATES, key=score, reverse=True)
        self.assertIn("water bottle", ranked[1][0])

    def test_valid_rejects_bad_lines(self):
        self.assertFalse(valid(""))
        self.assertFalse(valid("   "))
        self.assertFalse(valid("two\nlines"))
        self.assertFalse(valid("x" * 201))
        self.assertFalse(valid(" padded "))


if __name__ == "__main__":
    unittest.main()
