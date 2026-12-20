import unittest
from app import app, jokes


class JokeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_page(self):
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn(b"Next joke", page.data)
        self.assertTrue(any(j.encode() in page.data for j in jokes))

    def test_no_immediate_repeat(self):
        for i, current in enumerate(jokes):
            response = self.client.get("/api/joke", query_string={"exclude": i})
            self.assertEqual(response.status_code, 200)
            data = response.get_json()
            self.assertEqual(data["joke"], jokes[data["id"]])
            self.assertNotEqual(data["joke"], current)
            self.assertTrue(response.cache_control.no_store)

    def test_optional_exclusion(self):
        for query in ("", "?exclude=abc", "?exclude=999", "?exclude=-1"):
            self.assertIn(self.client.get("/api/joke" + query).get_json()["joke"], jokes)
