import unittest
from followup import follow


class CitationTests(unittest.TestCase):
    def test_follow(self):
        self.assertIn("GB39415 | L3348-3398", follow("event:97"))
        self.assertNotIn("L3432", follow("event:97"))
        self.assertIn("+L3432", follow("event:97", 40))
        self.assertIn("masthead light", follow("event:97", 40))

    def test_collision(self):
        self.assertIn("paperboy", follow("image:6"))
        self.assertIn("L1870-1872", follow("event:6"))

    def test_scope(self):
        with self.assertRaises(LookupError):
            follow("image:97")
        for ref in ("97", "event:-1", "event:1 and 2", "other:1"):
            with self.assertRaises(ValueError):
                follow(ref)
        with self.assertRaises(ValueError):
            follow("event:97", 61)


if __name__ == "__main__":
    unittest.main()
