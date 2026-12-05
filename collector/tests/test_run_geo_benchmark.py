"""Unit tests for safe Groq empty-completion diagnostics."""

import unittest
from urllib.error import HTTPError

from unittest.mock import patch

from collector.src.run_geo_benchmark import (
    EmptyProviderResponse,
    call_provider,
    extract_groq_text,
)


class GroqResponseDiagnosticsTests(unittest.TestCase):
    def test_extracts_nonempty_text(self):
        response = {"choices": [{"message": {"content": "Answer"}, "finish_reason": "stop"}]}
        self.assertEqual(extract_groq_text(response), "Answer")

    def test_empty_content_captures_finish_reason_and_safe_usage(self):
        response = {
            "choices": [{
                "message": {"role": "assistant", "content": "", "reasoning": "private reasoning"},
                "finish_reason": "length",
            }],
            "usage": {
                "prompt_tokens": 120,
                "completion_tokens": 700,
                "total_tokens": 820,
                "completion_tokens_details": {"reasoning_tokens": 690},
            },
        }
        with self.assertRaises(EmptyProviderResponse) as raised:
            extract_groq_text(response)
        details = raised.exception.details
        self.assertEqual(details["http_status"], 200)
        self.assertEqual(details["finish_reason"], "length")
        self.assertEqual(details["usage"]["reasoning_tokens"], 690)
        self.assertEqual(details["content_length"], 0)
        self.assertEqual(details["reasoning_length_chars"], len("private reasoning"))
        self.assertNotIn("reasoning", details)
        self.assertNotIn("private reasoning", str(details))

    def test_missing_choices_is_diagnostic_not_key_error(self):
        with self.assertRaises(EmptyProviderResponse) as raised:
            extract_groq_text({"choices": [], "usage": {"total_tokens": 10}})
        self.assertEqual(raised.exception.details["choices_count"], 0)
        self.assertIsNone(raised.exception.details["finish_reason"])

    def test_refusal_and_tool_calls_are_reported_without_payload(self):
        response = {
            "choices": [{
                "message": {
                    "content": None,
                    "refusal": "private refusal text",
                    "tool_calls": [{"id": "call-1", "function": {"name": "lookup"}}],
                },
                "finish_reason": "tool_calls",
            }]
        }
        with self.assertRaises(EmptyProviderResponse) as raised:
            extract_groq_text(response)
        details = raised.exception.details
        self.assertTrue(details["refusal_present"])
        self.assertEqual(details["tool_calls_count"], 1)
        self.assertNotIn("private refusal text", str(details))

    def test_non_string_content_reports_type(self):
        with self.assertRaises(EmptyProviderResponse) as raised:
            extract_groq_text({"choices": [{"message": {"content": [{"type": "text"}]}}]})
        self.assertEqual(raised.exception.details["content_type"], "list")
        self.assertIsNone(raised.exception.details["content_length"])


class GroqGenerationSettingsTests(unittest.TestCase):
    @patch.dict("os.environ", {"GROQ_API_KEY": "test-key"})
    @patch("collector.src.run_geo_benchmark.post_json")
    def test_uses_low_reasoning_and_reserved_completion_budget(self, mock_post_json):
        mock_post_json.return_value = {
            "choices": [{"message": {"content": "A concise answer"}, "finish_reason": "stop"}]
        }

        text, settings = call_provider("groq", "Prompt", "System prompt")

        self.assertEqual(text, "A concise answer")
        self.assertEqual(mock_post_json.call_args.args[3]["max_completion_tokens"], 2000)
        self.assertEqual(mock_post_json.call_args.args[3]["reasoning_effort"], "low")
        self.assertIs(mock_post_json.call_args.args[3]["include_reasoning"], False)
        self.assertEqual(settings["max_completion_tokens"], 2000)
        self.assertEqual(settings["reasoning_effort"], "low")
        self.assertIs(settings["include_reasoning"], False)




class ProviderRetryTests(unittest.TestCase):
    def _http_error(self, status, headers=None, body=b'{"error":{"message":"temporary"}}'):
        from email.message import Message
        from io import BytesIO
        response_headers = Message()
        for key, value in (headers or {}).items():
            response_headers[key] = value
        return HTTPError("https://example.test", status, "provider error", response_headers, BytesIO(body))

    @patch("collector.src.run_geo_benchmark.time.sleep")
    @patch("collector.src.run_geo_benchmark.urlopen")
    def test_retries_503_then_succeeds_and_records_retry_count(self, mock_urlopen, mock_sleep):
        from collector.src.run_geo_benchmark import post_json
        response = unittest.mock.MagicMock()
        response.__enter__.return_value.read.return_value = b'{"ok": true}'
        mock_urlopen.side_effect = [self._http_error(503), response]
        metadata = {}
        result = post_json("cloudflare", "https://example.test", {}, {}, metadata)
        self.assertEqual(result, {"ok": True})
        self.assertEqual(metadata["retry_count"], 1)
        self.assertEqual(mock_urlopen.call_count, 2)
        mock_sleep.assert_called_once_with(1)

    @patch("collector.src.run_geo_benchmark.time.sleep")
    @patch("collector.src.run_geo_benchmark.urlopen")
    def test_honors_retry_after_seconds(self, mock_urlopen, mock_sleep):
        from collector.src.run_geo_benchmark import post_json
        response = unittest.mock.MagicMock()
        response.__enter__.return_value.read.return_value = b'{"ok": true}'
        mock_urlopen.side_effect = [self._http_error(429, {"Retry-After": "3"}), response]
        post_json("cloudflare", "https://example.test", {}, {})
        mock_sleep.assert_called_once_with(3.0)

    @patch("collector.src.run_geo_benchmark.time.sleep")
    @patch("collector.src.run_geo_benchmark.urlopen")
    def test_does_not_retry_permanent_4xx(self, mock_urlopen, mock_sleep):
        from collector.src.run_geo_benchmark import ProviderAPIError, post_json
        mock_urlopen.side_effect = self._http_error(400)
        with self.assertRaises(ProviderAPIError) as raised:
            post_json("cloudflare", "https://example.test", {}, {})
        self.assertEqual(raised.exception.details["http_status"], 400)
        self.assertEqual(raised.exception.details["retry_count"], 0)
        self.assertEqual(mock_urlopen.call_count, 1)
        mock_sleep.assert_not_called()

    @patch("collector.src.run_geo_benchmark.time.sleep")
    @patch("collector.src.run_geo_benchmark.urlopen")
    def test_retries_transient_network_error(self, mock_urlopen, mock_sleep):
        from urllib.error import URLError
        from collector.src.run_geo_benchmark import post_json
        response = unittest.mock.MagicMock()
        response.__enter__.return_value.read.return_value = b'{"ok": true}'
        mock_urlopen.side_effect = [URLError("temporary connection failure"), response]
        metadata = {}
        result = post_json("cloudflare", "https://example.test", {}, {}, metadata)
        self.assertEqual(result, {"ok": True})
        self.assertEqual(metadata["retry_count"], 1)
        self.assertEqual(mock_urlopen.call_count, 2)
        mock_sleep.assert_called_once_with(1)

    @patch("collector.src.run_geo_benchmark.time.sleep")
    @patch("collector.src.run_geo_benchmark.urlopen")
    def test_stops_after_max_retries(self, mock_urlopen, mock_sleep):
        from collector.src.run_geo_benchmark import MAX_RETRIES, ProviderAPIError, post_json
        mock_urlopen.side_effect = self._http_error(503)
        with self.assertRaises(ProviderAPIError) as raised:
            post_json("cloudflare", "https://example.test", {}, {})
        self.assertEqual(mock_urlopen.call_count, MAX_RETRIES + 1)
        self.assertEqual(raised.exception.details["retry_count"], MAX_RETRIES)
        self.assertEqual(mock_sleep.call_count, MAX_RETRIES)



if __name__ == "__main__":
    unittest.main()
