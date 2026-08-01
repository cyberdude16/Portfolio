import os
import sqlite3
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shortener.db import LinkStore  # noqa: E402


class TestLinkStore(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.tmpdir.name, "links.db")
        self.store = LinkStore(self.db_path)

    def tearDown(self):
        self.store.close()
        self.tmpdir.cleanup()

    def test_save_and_lookup(self):
        self.store.save("abc123", "https://example.com")
        self.assertEqual(self.store.lookup("abc123"), "https://example.com")

    def test_missing_code_returns_none(self):
        self.assertIsNone(self.store.lookup("zzz"))

    def test_code_exists(self):
        self.store.save("abc123", "https://example.com")
        self.assertTrue(self.store.code_exists("abc123"))
        self.assertFalse(self.store.code_exists("nope00"))

    def test_save_ignores_duplicate_code(self):
        self.store.save("abc123", "https://first.com")
        self.store.save("abc123", "https://second.com")
        self.assertEqual(self.store.lookup("abc123"), "https://first.com")

    def test_count(self):
        self.assertEqual(self.store.count(), 0)
        self.store.save("aaa111", "https://a.com")
        self.store.save("bbb222", "https://b.com")
        self.assertEqual(self.store.count(), 2)

    def test_persistence_across_instances(self):
        self.store.save("abc123", "https://example.com")
        self.store.close()
        reopened = LinkStore(self.db_path)
        self.assertEqual(reopened.lookup("abc123"), "https://example.com")


if __name__ == "__main__":
    unittest.main()
