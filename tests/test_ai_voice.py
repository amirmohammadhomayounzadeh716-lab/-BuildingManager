import unittest
from building_manager.ai_voice import _endpoint


class VoiceEndpointTests(unittest.TestCase):
    def test_openai_compatible_audio_endpoint(self):
        self.assertEqual(_endpoint("https://api.example.com/v1", "/audio/transcriptions"),
                         "https://api.example.com/v1/audio/transcriptions")

    def test_rejects_insecure_remote_endpoint(self):
        with self.assertRaises(ValueError):
            _endpoint("http://api.example.com/v1", "/audio/speech")

    def test_rejects_credentials_in_url(self):
        with self.assertRaises(ValueError):
            _endpoint("https://user:pass@example.com/v1", "/audio/speech")


if __name__ == "__main__":
    unittest.main()
