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

    def test_reopen_without_event_ids(self):
        import sqlite3
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        import followup

        key = follow("event:97").splitlines()[2]
        with tempfile.TemporaryDirectory() as folder:
            db = Path(folder) / "rebuilt.db"
            with sqlite3.connect(db) as conn:
                conn.execute("CREATE TABLE sources (code TEXT, local_path TEXT)")
                conn.execute("INSERT INTO sources VALUES ('GB39415','edition.txt')")
            conn.close()
            original = next((followup.DB.parent / "sources/raw").glob("british*.txt"))
            copy = db.parent / "edition.txt"
            copy.write_bytes(original.read_bytes())
            with patch.object(followup, "DB", db):
                self.assertIn("+L3432", follow(key, 40))
                copy.write_bytes(b"Inserted line\n" + original.read_bytes())
                with self.assertRaisesRegex(ValueError, "Cited text changed"):
                    follow(key)

    def test_shared_passage(self):
        first = follow("event:5").splitlines()[2]
        second = follow("event:89").splitlines()[2]
        self.assertEqual(first, second)
        self.assertNotIn("event:", follow(first))
        self.assertIn("L1360-1381", first)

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
