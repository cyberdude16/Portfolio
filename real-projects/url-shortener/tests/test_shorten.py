import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shortener.shorten import generate_code, is_valid_url  # noqa: E402


class TestShorten(unittest.TestCase):
    def test_code_length_and_charset(self):
        code = generate_code()
        self.assertEqual(len(code), 6)
        self.assertTrue(all(c.isalnum() for c in code))

    def test_seeded_codes_are_deterministic(self):
        self.assertEqual(generate_code(seed=42), generate_code(seed=42))

    def test_codes_are_not_all_identical(self):
        codes = {generate_code() for _ in range(200)}
        self.assertGreater(len(codes), 1)

    def test_valid_urls(self):
        for url in ("https://example.com", "http://example.com/a?b=1"):
            self.assertTrue(is_valid_url(url))

    def test_invalid_urls(self):
        for url in ("example.com", "ftp://x", "", "https://a b", "http://"):
            self.assertFalse(is_valid_url(url))


if __name__ == "__main__":
    unittest.main()
