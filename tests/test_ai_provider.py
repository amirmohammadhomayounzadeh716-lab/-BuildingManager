import json
import unittest
import urllib.error
from unittest.mock import patch

from building_manager.ai_provider import request_ai


class FakeResponse:
    def __init__(self, payload): self.payload = payload
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def read(self, size=-1): return self.payload


class AIProviderTests(unittest.TestCase):
    def setUp(self):
        self.response = {"choices": [{"message": {"content": "سلام"}}]}

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_api_https_bearer_and_completion_path(self, mocked):
        mocked.return_value = FakeResponse(json.dumps(self.response).encode())
        self.assertEqual(request_ai("سلام", "api", "https://example.com/v1", "model-x", "secret"), "سلام")
        req = mocked.call_args.args[0]
        self.assertEqual(req.full_url, "https://example.com/v1/chat/completions")
        self.assertEqual(req.get_header("Authorization"), "Bearer secret")
        self.assertEqual(json.loads(req.data.decode())["messages"], [{"role": "user", "content": "سلام"}])

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_local_without_key(self, mocked):
        mocked.return_value = FakeResponse(json.dumps(self.response).encode())
        self.assertEqual(request_ai("hello", "local", "http://127.0.0.1:11434/v1", "llama"), "سلام")
        self.assertIsNone(mocked.call_args.args[0].get_header("Authorization"))

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_full_completion_url_is_not_duplicated(self, mocked):
        mocked.return_value = FakeResponse(json.dumps(self.response).encode())
        request_ai("hello", "local", "http://localhost:8000/v1/chat/completions", "m")
        self.assertEqual(mocked.call_args.args[0].full_url, "http://localhost:8000/v1/chat/completions")

    def test_api_requires_key_and_https(self):
        with self.assertRaises(ValueError): request_ai("hello", "api", "https://example.com/v1", "m")
        with self.assertRaisesRegex(ValueError, "HTTPS"): request_ai("hello", "api", "http://example.com/v1", "m", "key")

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_local_loopback_http_may_use_local_key(self, mocked):
        mocked.return_value = FakeResponse(json.dumps(self.response).encode())
        request_ai("hello", "local", "http://127.0.0.1:11434/v1", "m", "local-key")
        self.assertEqual(mocked.call_args.args[0].get_header("Authorization"), "Bearer local-key")

    def test_local_remote_http_rejects_api_key(self):
        with self.assertRaisesRegex(ValueError, "HTTPS"):
            request_ai("hello", "local", "http://192.168.1.20:11434/v1", "m", "key")

    def test_rejects_invalid_provider_and_endpoint(self):
        with self.assertRaises(ValueError): request_ai("hello", "other", "https://example.com/v1", "m", "key")
        with self.assertRaises(ValueError): request_ai("hello", "local", "file:///tmp/x", "m")

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_chat_history_is_bounded_and_ordered(self, mocked):
        mocked.return_value = FakeResponse(json.dumps(self.response).encode())
        messages = [{"role": "user", "content": "old"}] * 25
        messages[-1] = {"role": "user", "content": "new"}
        request_ai("new", "local", "http://localhost:11434/v1", "m", messages=messages)
        sent = json.loads(mocked.call_args.args[0].data.decode())["messages"]
        self.assertEqual(len(sent), 20)
        self.assertEqual(sent[-1]["content"], "new")

    def test_rejects_invalid_chat_history(self):
        with self.assertRaises(ValueError):
            request_ai("hello", "local", "http://localhost:11434/v1", "m",
                       messages=[{"role": "assistant", "content": "wrong final role"}])

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_http_error_does_not_expose_body(self, mocked):
        error = urllib.error.HTTPError("https://example.com", 401, "Unauthorized", {}, None)
        error.read = lambda size=-1: b"secret-token-should-not-leak"
        mocked.side_effect = error
        with self.assertRaises(RuntimeError) as caught:
            request_ai("hello", "api", "https://example.com/v1", "m", "secret")
        self.assertNotIn("secret-token", str(caught.exception))
        self.assertIn("401", str(caught.exception))

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_malformed_response_is_rejected(self, mocked):
        mocked.return_value = FakeResponse(b'{"unexpected": true}')
        with self.assertRaisesRegex(RuntimeError, "قالب OpenAI"):
            request_ai("hello", "local", "http://localhost:11434/v1", "m")

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_text_blocks_are_supported(self, mocked):
        payload = {"choices": [{"message": {"content": [{"type": "text", "text": "A"}, {"type": "text", "text": "B"}]}}]}
        mocked.return_value = FakeResponse(json.dumps(payload).encode())
        self.assertEqual(request_ai("hello", "local", "http://localhost:11434/v1", "m"), "A B")


if __name__ == "__main__": unittest.main()