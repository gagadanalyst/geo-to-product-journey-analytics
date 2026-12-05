"""Unit tests for safe Groq empty-completion diagnostics."""

import unittest

from collector.src.run_geo_benchmark import EmptyProviderResponse, extract_groq_text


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


if __name__ == "__main__":
    unittest.main()
