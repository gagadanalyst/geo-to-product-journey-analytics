import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import extract_vendor_page_text as extract


class ExtractVendorPageTextTests(unittest.TestCase):
    def test_excludes_hidden_elements(self):
        blocks = extract.extract_blocks(b"<p>keep</p><script>bad</script><style>bad</style><noscript>bad</noscript><svg><text>bad</text></svg>")
        self.assertEqual([block["text"] for block in blocks], ["keep"])

    def test_extracts_structure_and_preserves_order(self):
        blocks = extract.extract_blocks(b"<h2>  Heading </h2><p> Paragraph\n text </p><ul><li>First</li><li>Second</li></ul>")
        self.assertEqual([block["block_type"] for block in blocks], ["heading_h2", "paragraph", "list_item", "list_item"])
        self.assertEqual([block["text"] for block in blocks], ["Heading", "Paragraph text", "First", "Second"])

    def test_empty_blocks_are_omitted(self):
        self.assertEqual(extract.extract_blocks(b"<p> \n </p><p>text</p>")[0]["text"], "text")

    def test_semantic_scope_keeps_article_and_main_content(self):
        html = b"<body><div class='topbar'><p>chrome</p></div><main><article><h1>Article</h1><p>Text</p></article></main></body>"
        blocks = extract.extract_blocks(html)
        self.assertEqual([b["text"] for b in blocks], ["Article", "Text"])
        self.assertEqual([b["semantic_scope"] for b in blocks], ["article", "article"])
        self.assertTrue(all("article" in "/".join(b["ancestor_path"]) for b in blocks))

    def test_excludes_navigation_wrapped_in_div_elements(self):
        html = b"<body><div class='topbar__menu'><p>Release Notes</p></div><main role='main'><ul class='breadcrumbs'><li>Help Center</li></ul><article><p>Article body</p></article></main></body>"
        self.assertEqual([b["text"] for b in extract.extract_blocks(html)], ["Article body"])

    def test_collapses_only_responsive_duplicate_headings(self):
        html = b"<div id='main'><div class='ssr-variant'><h1>Plans</h1></div><div class='ssr-variant'><h1>Plans</h1></div><div class='ssr-variant'><h1>Plans</h1></div><h1>Plans</h1><h1>Plans</h1></div>"
        blocks = extract.extract_blocks(html)
        headings = [b for b in blocks if b["block_type"] == "heading_h1"]
        self.assertEqual([b["text"] for b in headings], ["Plans", "Plans", "Plans"])

    def test_extracts_standalone_article_links_and_buttons(self):
        html = b"<article><div><a href='/guide'>Read the guide</a><button>Start setup</button><p><a href='/nested'>Nested link</a></p></div><div class='topbar'><a href='/nav'>Navigation</a></div></article>"
        blocks = extract.extract_blocks(html)
        self.assertEqual([(b["block_type"], b["text"]) for b in blocks], [
            ("link", "Read the guide"),
            ("button", "Start setup"),
            ("paragraph", "Nested link"),
        ])
        self.assertEqual(blocks[0]["href"], "/guide")

    def test_nested_paragraph_inside_link_or_button_is_emitted_once(self):
        html = b"<article><a href='/signup'><span><p>Sign up</p></span></a><button><p>Get a quote</p></button></article>"
        blocks = extract.extract_blocks(html)
        self.assertEqual([(b["block_type"], b["text"]) for b in blocks], [
            ("link", "Sign up"),
            ("button", "Get a quote"),
        ])
        self.assertEqual(blocks[0]["href"], "/signup")

    def test_independent_paragraphs_remain_intact(self):
        html = b"<article><a href='/guide'><p>Read the guide</p></a><p>Separate explanation.</p></article>"
        blocks = extract.extract_blocks(html)
        self.assertEqual([(b["block_type"], b["text"]) for b in blocks], [
            ("link", "Read the guide"),
            ("paragraph", "Separate explanation."),
        ])

    def test_preserves_named_pricing_card_group(self):
        html = b"<div id='main'><div data-framer-name='card1'><h3>Free</h3><p>Free forever</p></div></div>"
        blocks = extract.extract_blocks(html)
        self.assertEqual([block["group_id"] for block in blocks], ["card1", "card1"])

    def test_assigns_existing_plan_groups_to_comparison_blocks(self):
        html = b"""<div data-framer-name='MXP &amp; Competitor Stack'>
          <div data-framer-name='Free'><div data-framer-name='available-desktop'><p>Available</p></div></div>
          <div data-framer-name='Growth'><div data-framer-name='available-mobile'><p>Available</p></div></div>
          <div data-framer-name='Enterprise'><p>Not available</p></div>
        </div>"""
        blocks = extract.extract_blocks(html)
        self.assertEqual([b["group_id"] for b in blocks], ["card1", "card2", "card3"])
        self.assertEqual([b.get("responsive_context") for b in blocks], ["desktop", "mobile", None])

    def test_ambiguous_plan_path_does_not_get_group_id(self):
        html = b"<div data-framer-name='MXP &amp; Competitor Stack'><div data-framer-name='Free'><div data-framer-name='Growth'><p>Ambiguous</p></div></div></div>"
        block = extract.extract_blocks(html)[0]
        self.assertNotIn("group_id", block)

    def test_preserves_desktop_and_mobile_availability_variants(self):
        html = b"<div data-framer-name='MXP &amp; Competitor Stack'><div data-framer-name='Free'><div data-framer-name='available-desktop'><p>Available</p></div><div data-framer-name='available-mobile'><p>Available</p></div></div></div>"
        blocks = extract.extract_blocks(html)
        self.assertEqual([(b["text"], b["responsive_context"], b["group_id"]) for b in blocks], [
            ("Available", "desktop", "card1"),
            ("Available", "mobile", "card1"),
        ])

    def test_keeps_posthog_product_links_and_filters_page_controls(self):
        html = b"<article><a href='/docs/api'>Use the API</a><button>Ask PostHog AI</button><button>Copy page</button><button>Helpful</button><button>Could be better</button></article>"
        blocks = extract.extract_blocks(html)
        self.assertEqual([(b["block_type"], b["text"]) for b in blocks], [
            ("link", "Use the API"),
            ("button", "Ask PostHog AI"),
        ])

    def test_source_id_is_deterministic_and_distinguishes_url_variants(self):
        url = "https://vendor.example/pricing?plan=free"
        self.assertEqual(extract.source_id(url), extract.source_id(url))
        self.assertNotEqual(extract.source_id(url), extract.source_id("https://vendor.example/pricing?plan=growth"))

    def test_matches_html_file_to_metadata_and_preserves_provenance(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            body_name = "vendor_example_page"
            (folder / f"{body_name}.body").write_bytes(b"<article><h1>Page</h1></article>")
            metadata = {
                "requested_url": "https://vendor.example/page",
                "final_url": "https://vendor.example/page",
                "page_title": "Page title",
                "collection_timestamp_utc": "2026-12-03T00:00:00+00:00",
                "sha256": "capture-hash",
                "content_type": "text/html; charset=utf-8",
            }
            (folder / f"01-{body_name}.json").write_text(json.dumps(metadata), encoding="utf-8")
            sources = extract.load_sources(folder)
        self.assertEqual(len(sources), 1)
        self.assertEqual(sources[0]["vendor_source_id"], extract.source_id(metadata["requested_url"]))
        self.assertEqual(sources[0]["original_html_sha256"], "capture-hash")
        self.assertEqual(sources[0]["requested_url"], metadata["requested_url"])

    def test_rejects_missing_or_mismatched_metadata(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / "vendor_example_page.body").write_bytes(b"<p>text</p>")
            with self.assertRaisesRegex(ValueError, "missing metadata"):
                extract.load_sources(folder)
            (folder / "01-other_example_page.json").write_text(json.dumps({"requested_url": "https://other.example/page"}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "body/metadata mismatch"):
                extract.load_sources(folder)


if __name__ == "__main__":
    unittest.main()
