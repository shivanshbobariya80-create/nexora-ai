import unittest
from unittest.mock import patch
from engine import chat

class EngineTests(unittest.TestCase):
    @patch("engine.requests.post")
    def test_local(self, post):
        post.return_value.json.return_value = {"choices": [{"message": {"content": "Hello"}}]}
        self.assertEqual(chat([], "llama3.2"), "Hello")
        self.assertTrue(post.call_args.args[0].startswith("http://127.0.0.1"))
    def test_missing_cloud_key(self):
        with self.assertRaises(ValueError):
            chat([], "model", online=True)
    @patch("engine.requests.post")
    def test_cloud(self, post):
        post.return_value.json.return_value = {"choices": [{"message": {"content": "Hello"}}]}
        self.assertEqual(chat([], "model", "test-key", True), "Hello")
        self.assertEqual(post.call_args.kwargs["headers"]["Authorization"], "Bearer test-key")

if __name__ == "__main__":
    unittest.main()
