import json
import unittest
from unittest.mock import patch

from building_manager.ai_provider import request_ai


class FakeResponse:
    def __init__(self, payload): self.payload = payload
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def read(self, size=-1): return self.payload


class NativeProviderTests(unittest.TestCase):
    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_anthropic_uses_native_headers_and_schema(self, mocked):
        payload = {"content": [{"type": "text", "text": "سلام"}]}
        mocked.return_value = FakeResponse(json.dumps(payload).encode())
        answer = request_ai("x", "anthropic", "https://api.anthropic.com", "claude-test", "secret")
        self.assertEqual(answer, "سلام")
        req = mocked.call_args.args[0]
        self.assertEqual(req.full_url, "https://api.anthropic.com/v1/messages")
        self.assertEqual(req.get_header("X-api-key"), "secret")
        body = json.loads(req.data.decode())
        self.assertEqual(body["messages"], [{"role": "user", "content": "x"}])
        self.assertIn("max_tokens", body)

    @patch("building_manager.ai_provider.urllib.request.urlopen")
    def test_gemini_uses_native_generate_content_schema(self, mocked):
        payload = {"candidates": [{"content": {"parts": [{"text": "سلام"}]}}]}
        mocked.return_value = FakeResponse(json.dumps(payload).encode())
        answer = request_ai("x", "gemini", "https://generativelanguage.googleapis.com/v1beta", "gemini-test", "secret")
        self.assertEqual(answer, "سلام")
        req = mocked.call_args.args[0]
        self.assertIn(":generateContent?key=secret", req.full_url)
        body = json.loads(req.data.decode())
        self.assertEqual(body["contents"][0]["parts"][0]["text"], "x")


if __name__ == "__main__":
    unittest.main()
