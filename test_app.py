import unittest
from unittest.mock import patch

import requests

import app as backend
from patterns import ALL_PATTERNS, first_last_swap, fibonacci_shift

WORDS = ["APPLE", "HOUSE", "TRAIN", "QUICK", "ZEBRA", "LEVEL", "MAGIC", "OCEAN"]


class PatternTests(unittest.TestCase):
    def test_known_results(self):
        self.assertEqual(first_last_swap("APPLE"), "EPPLA")
        self.assertEqual(fibonacci_shift("APPLE"), "BQROJ")

    def test_no_two_patterns_do_the_same_thing(self):
        outputs = {tuple(p(w) for w in WORDS) for p in ALL_PATTERNS}
        self.assertEqual(len(outputs), len(ALL_PATTERNS))


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.client = backend.app.test_client()

    @patch("app.requests.get")
    def test_never_returns_an_unscrambled_word(self, get):
        get.return_value.json.return_value = [{"word": "level"}]
        for _ in range(200):
            data = self.client.get("/get_patterned_word").get_json()
            self.assertEqual(data["original_word"], "LEVEL")
            self.assertNotEqual(data["transformed_word"], "LEVEL")

    @patch("app.requests.get", side_effect=requests.exceptions.ConnectionError("secret detail"))
    def test_errors_do_not_leak_details(self, get):
        response = self.client.get("/get_patterned_word")
        self.assertEqual(response.status_code, 500)
        self.assertNotIn("secret detail", response.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
