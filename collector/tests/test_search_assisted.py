"""Tests for search-assisted GEO source retrieval and prompt construction."""
import json
import unittest
from unittest.mock import MagicMock, patch

from collector.src.search_assisted import fetch_search_context, render_search_context


class SearchAssistedTests(unittest.TestCase):
    @patch("collector.src.search_assisted.urlopen")
    def test_fetches_and_normalizes_search_results(self, mock_urlopen):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = json.dumps({
            "results": [
                {"title": "PostHog docs", "url": "https://posthog.com/docs", "content": "Docs snippet",
                 "score": 0.9, "published_date": "2026-12-01"},
                {"title": "Invalid", "url": "javascript:alert(1)", "content": "ignored"},
            ]
        }).encode()
        mock_urlopen.return_value = response
        result = fetch_search_context("product analytics", "test-key")
        self.assertEqual(result["provider"], "tavily")
        self.assertEqual(result["query"], "product analytics")
        self.assertEqual(len(result["results"]), 1)
        self.assertEqual(result["results"][0]["url"], "https://posthog.com/docs")
        body = json.loads(mock_urlopen.call_args.args[0].data)
        self.assertEqual(body["max_results"], 5)
        self.assertFalse(body["include_answer"])

    def test_renders_sources_without_mutating_prompt(self):
        prompt = "Compare product analytics platforms."
        results = [{"title": "Docs", "url": "https://example.com/docs", "content": "Evidence"}]
        rendered = render_search_context(prompt, results)
        self.assertTrue(rendered.startswith(prompt))
        self.assertIn("https://example.com/docs", rendered)
        self.assertIn("Evidence", rendered)

    def test_rejects_empty_results(self):
        with self.assertRaises(RuntimeError):
            render_search_context("Prompt", [])


if __name__ == "__main__":
    unittest.main()
