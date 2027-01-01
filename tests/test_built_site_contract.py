from __future__ import annotations

from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"

PERSON_ID = "https://h20zhang.github.io/#person"
IDENTITY_URLS = {
    "https://github.com/H20Zhang",
    "https://scholar.google.com/citations?user=PLwImrcAAAAJ",
    "https://www.linkedin.com/in/hao-zhang-ai",
}
TQEX_PAPERS = {
    "/publications/#SIGMOD-26-2",
    "/publications/#VLDB-24",
    "/publications/#SIGMOD-25-2",
}
GES_RELATED_GRAPH_PAPERS = {
    "/publications/#ICDE-24-1",
    "/publications/#ICDE-24-2",
    "/publications/#DASFAA-25",
}
BLOG_POST_PATHS = (
    Path("blog/2026/next-gen-agent-en/index.html"),
    Path("blog/2026/next-gen-agent-zh/index.html"),
)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.anchors: list[dict[str, str]] = []
        self.buttons: list[dict[str, str]] = []
        self.images: list[dict[str, str]] = []
        self.json_ld: list[str] = []
        self.metas: list[dict[str, str]] = []
        self.title_parts: list[str] = []
        self.selected_systems_text_parts: list[str] = []
        self.selected_systems_items = 0
        self._in_json_ld = False
        self._json_ld_parts: list[str] = []
        self._in_title = False
        self._selected_systems_depth = 0

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        attributes = {key: value or "" for key, value in attrs}

        if tag == "a":
            self.anchors.append(attributes)
        elif tag == "button":
            self.buttons.append(attributes)
        elif tag == "img":
            self.images.append(attributes)
        elif tag == "meta":
            self.metas.append(attributes)
        elif tag == "title":
            self._in_title = True
        elif tag == "script" and attributes.get("type") == "application/ld+json":
            self._in_json_ld = True
            self._json_ld_parts = []

        if tag == "section" and attributes.get("aria-labelledby") == "selected-systems":
            self._selected_systems_depth = 1
        elif tag == "section" and self._selected_systems_depth:
            self._selected_systems_depth += 1
        elif tag == "li" and self._selected_systems_depth:
            self.selected_systems_items += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_json_ld:
            self.json_ld.append("".join(self._json_ld_parts))
            self._in_json_ld = False
            self._json_ld_parts = []
        elif tag == "section" and self._selected_systems_depth:
            self._selected_systems_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_parts.append(data)
        if self._in_json_ld:
            self._json_ld_parts.append(data)
        if self._selected_systems_depth:
            self.selected_systems_text_parts.append(data)

    @property
    def title(self) -> str:
        return "".join(self.title_parts).strip()

    @property
    def selected_systems_text(self) -> str:
        return " ".join("".join(self.selected_systems_text_parts).split())


def parse_page(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def visible_text(html: str) -> str:
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", html)).split())


def homepage_section(html: str, section_id: str) -> str:
    match = re.search(
        rf'<section\b[^>]*aria-labelledby="{re.escape(section_id)}"[^>]*>(.*?)</section>',
        html,
        re.DOTALL,
    )
    if match is None:
        raise AssertionError(f"homepage section not found: {section_id}")
    return match.group(1)


def compiled_css_rule(css: str, selector: str) -> dict[str, str]:
    pattern = re.compile(
        rf"(?:^|\ufeff|(?<=[{{}},;]))\s*{re.escape(selector)}\{{([^{{}}]+)\}}"
    )
    match = pattern.search(css)
    if match is None:
        raise AssertionError(f"compiled CSS rule not found: {selector}")

    declarations: dict[str, str] = {}
    for declaration in match.group(1).split(";"):
        if ":" not in declaration:
            continue
        property_name, value = declaration.split(":", 1)
        declarations[property_name.strip()] = value.strip()
    return declarations


def compiled_css_cascade_rule(css: str, selector: str) -> dict[str, str]:
    pattern = re.compile(
        rf"(?:^|\ufeff|(?<=[{{}},;]))\s*{re.escape(selector)}\{{([^{{}}]+)\}}"
    )
    matches = pattern.findall(css)
    if not matches:
        raise AssertionError(f"compiled CSS rule not found: {selector}")

    declarations: dict[str, str] = {}
    for block in matches:
        for declaration in block.split(";"):
            if ":" not in declaration:
                continue
            property_name, value = declaration.split(":", 1)
            declarations[property_name.strip()] = value.strip()
    return declarations


def compiled_css_optional_cascade_rule(css: str, selector: str) -> dict[str, str]:
    pattern = re.compile(
        rf"(?:^|\ufeff|(?<=[{{}},;]))\s*{re.escape(selector)}\{{([^{{}}]+)\}}"
    )
    declarations: dict[str, str] = {}
    for block in pattern.findall(css):
        for declaration in block.split(";"):
            if ":" not in declaration:
                continue
            property_name, value = declaration.split(":", 1)
            declarations[property_name.strip()] = value.strip()
    return declarations

class BuiltSiteContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        homepage = SITE / "index.html"
        if not homepage.exists():
            raise AssertionError("run the Jekyll build before built-site contract tests")
        cls.homepage = parse_page(homepage)
        cls.css = (SITE / "assets" / "css" / "main.css").read_text(
            encoding="utf-8"
        )

    def test_homepage_schema_identifies_hao_zhang(self):
        self.assertEqual(
            self.homepage.title,
            "Hao Zhang — Recursive Self-Improvement in Multi-Agent AI Systems",
        )
        self.assertEqual(len(self.homepage.json_ld), 1)

        schema = json.loads(self.homepage.json_ld[0])
        graph = schema.get("@graph", [])
        nodes_by_type = {node.get("@type"): node for node in graph}
        self.assertEqual(
            set(nodes_by_type),
            {"WebSite", "ProfilePage", "Person"},
        )

        person = nodes_by_type["Person"]
        self.assertEqual(person["@id"], PERSON_ID)
        self.assertEqual(set(person["alternateName"]), {"张颢", "H20Zhang"})
        self.assertIn("Recursive self-improvement in multi-agent AI systems", person["knowsAbout"])
        self.assertIn("Autonomous research for agent harnesses and data systems", person["knowsAbout"])
        self.assertIn("Agent learning in scalable environments", person["knowsAbout"])
        self.assertIn("Context and memory for long-horizon agents", person["knowsAbout"])
        self.assertEqual(person["worksFor"]["name"], "ByteDance")
        self.assertEqual(set(person["sameAs"]), IDENTITY_URLS)

        og_image = next(
            meta.get("content", "")
            for meta in self.homepage.metas
            if meta.get("property") == "og:image"
        )
        self.assertTrue(og_image.startswith("https://"), og_image)

    def test_homepage_separates_personal_identity_from_current_focus(self):
        html = (SITE / "index.html").read_text(encoding="utf-8")
        intro = re.search(r'<div class="about-intro">(.*?)</div>', html, re.DOTALL)
        self.assertIsNotNone(intro)
        intro_text = visible_text(intro.group(1))
        subtitle = re.search(r'<p class="desc">(.*?)</p>', html, re.DOTALL)
        self.assertIsNotNone(subtitle)
        self.assertEqual(visible_text(subtitle.group(1)), "Senior Research Scientist at ByteDance")
        lead = intro.group(1).split('<div class="about-background">', 1)[0]
        self.assertEqual([visible_text(p) for p in re.findall(r"<p>(.*?)</p>", lead, re.DOTALL)], [
            "I study recursive self-improvement in multi-agent AI systems. My research spans three complementary directions.",
        ])
        self.assertEqual([visible_text(item) for item in re.findall(r"<li>(.*?)</li>", lead, re.DOTALL)], [
            "Autonomous Research for Agent Harnesses and Data Systems",
            "Context and Memory for Long-Horizon Agents",
            "Agent Learning in Scalable Environments",
        ])
        self.assertIn("Previously at Huawei, I led multiple teams in data infrastructure research and engineering.", intro_text)
        self.assertNotIn("GES", intro_text)
        self.assertNotIn("AutoIA", intro_text)

        focus = visible_text(homepage_section(html, "current-focus"))
        for phrase in (
            "I founded and lead AutoIA (Automated Intelligence Architecture Platform)",
            "autonomously research and improve the very systems that underpin their own intelligence",
            "alternative designs for context management, memory, tools, and skills",
            "extensible semantic data infrastructure",
            "Volcano Engine ContextSearch",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, focus)
        self.assertNotIn("Next, I am training models", focus)
        self.assertIn("/projects/1_autoia/", homepage_section(html, "current-focus"))

    def test_homepage_research_directions_render_in_source_order(self):
        html = (SITE / "index.html").read_text(encoding="utf-8")
        directions = homepage_section(html, "research-directions")
        headings = [visible_text(h) for h in re.findall(r"<h3[^>]*>(.*?)</h3>", directions, re.DOTALL)]

        # Only topics with papers belong to the shared publications index.
        data = (ROOT / "_data" / "research_areas.yml").read_text(encoding="utf-8")
        blocks = re.split(r"(?m)^- id: ", data)[1:]
        self.assertEqual(len(blocks), 6)
        paper_count = len(re.findall(r"(?m)^    - (\S+)$", data))
        self.assertIn(f"{paper_count // 10 * 10}+ research papers", visible_text(homepage_section(html, "highlights")))
        self.assertEqual(headings, [
            "Autonomous Research",
            "Context & Memory for Long-Horizon Agents",
            "Agent Learning in Scalable Environments",
            "AI-Powered Data Systems",
            "Scalable Retrieval Systems",
            "Distributed & Hardware-Accelerated Data Systems",
        ])
        self.assertNotIn("about-research-keywords", directions)
        areas = directions.split('<div class="about-research-area">')[1:]
        self.assertEqual(len(areas), 6)
        questions = [
            "How can AI agents autonomously design, evaluate, and improve their own harnesses and data systems?",
            "What should agents remember from one task, and how can they retrieve and reuse it on the next?",
            "How do the scale and diversity of training environments affect an agent’s ability to generalize to unseen tasks?",
            "How can databases query unstructured data as reliably and efficiently as relational data?",
            "How can we keep vector search and graph queries fast as data grows and changes?",
            "How can we efficiently execute SQL and graph workloads across distributed machines and heterogeneous accelerators?",
        ]
        for area, question in zip(areas, questions):
            self.assertIn(question, visible_text(area))
        self.assertNotIn("<a ", areas[2])
        self.assertNotIn("<ul", areas[2])
        self.assertIn('href="/publications/#scalable-systems"', areas[5])
        self.assertIn('href="/publications/#hardware-acceleration"', areas[5])
        self.assertIn('href="/publications/#SIGMOD-22-1">SeccoSQL</a>', areas[5])
        self.assertIn('href="/publications/#SIGMOD-26-2">TQEX</a>', areas[5])
        publications = (SITE / "publications" / "index.html").read_text(encoding="utf-8")
        for block in blocks:
            area_id = block.split("\n", 1)[0].strip()
            count = len(re.findall(r"(?m)^    - (\S+)$", block))
            with self.subTest(area=area_id):
                label = "1 paper" if count == 1 else f"{count} papers"
                self.assertIn(f'href="/publications/#{area_id}">{label}', directions)
                self.assertIn(f'id="{area_id}"', publications)
                self.assertRegex(
                    publications,
                    rf'data-research-area="{area_id}">[^<]*<span class="research-area-count">{count}</span>',
                )

        for area, count in zip(areas, [1, 1, 0, 1, 1, 2]):
            with self.subTest(area=visible_text(area)[:40]):
                self.assertEqual(area.count("<p>"), 1)
                groups = re.findall(r'<ul class="about-research-papers"[^>]*>(.*?)</ul>', area, re.DOTALL)
                self.assertEqual(len(groups), count)
                for links in groups:
                    self.assertLessEqual(links.count("<li>"), 3)
                    self.assertIn('<li class="about-research-all">', links)
        rsi = areas[0]
        self.assertIn('href="/projects/1_autoia/">AutoIA</a>', rsi)
        self.assertIn('href="/publications/#Arxiv-26-3">AdaMM</a>', rsi)

        ids = re.findall(r'<h2 class="about-section-label" id="([^"]+)"', html)
        self.assertEqual(ids, [
            "current-focus", "highlights", "research-directions",
            "selected-systems", "selected-publications", "recent-news",
        ])

    def test_research_direction_grid_has_desktop_and_mobile_layouts(self):
        desktop = compiled_css_rule(self.css, ".about-research-grid")
        mobile = compiled_css_cascade_rule(self.css, ".about-research-grid")
        self.assertEqual(desktop.get("display"), "grid")
        self.assertEqual(
            re.sub(r"\s+", "", desktop.get("grid-template-columns", "")),
            "repeat(2,minmax(0,1fr))",
        )
        self.assertEqual(
            re.sub(r"\s+", "", mobile.get("grid-template-columns", "")),
            "minmax(0,1fr)",
        )

    def test_homepage_connect_section_has_contact_method(self):
        html = (SITE / "index.html").read_text(encoding="utf-8")
        connect_match = re.search(
            r'<div class="about-hero-connect" id="collaboration-internship">(.*?)</div>',
            html,
            re.DOTALL,
        )
        self.assertIsNotNone(connect_match)
        connect = visible_text(connect_match.group(1))
        self.assertGreater(len(connect.split()), 15)
        self.assertLess(len(connect.split()), 85)
        self.assertRegex(connect.lower(), r"(?:\[at\]|@)")

    def test_generated_main_stylesheet_uses_build_specific_cache_key(self):
        homepage_html = (SITE / "index.html").read_text(encoding="utf-8")
        stylesheet = re.search(
            r'href="/assets/css/main\.css\?v=([^\"]+)"', homepage_html
        )

        self.assertIsNotNone(stylesheet)
        self.assertRegex(stylesheet.group(1), r"^\d{10}$")
        self.assertNotEqual(
            stylesheet.group(1), "d41d8cd98f00b204e9800998ecf8427e"
        )

    def test_light_theme_uses_monograph_terracotta_palette(self):
        root_rule = compiled_css_rule(self.css, ":root")
        expected = {
            "--global-bg-color": "#fff",
            "--global-surface-color": "#fff",
            "--global-section-alt-color": "#f7f6f4",
            "--global-navbar-bg-color": "#fff",
            "--global-text-color": "#161618",
            "--global-text-color-light": "#5f5d59",
            "--global-theme-color": "#d94e1f",
            "--global-hover-color": "#b53c14",
            "--global-section-accent-color": "#c2451b",
            "--global-divider-color": "#e7e5e0",
        }

        for property_name, value in expected.items():
            with self.subTest(property_name=property_name):
                actual = root_rule.get(property_name, "")
                self.assertEqual(
                    re.sub(r"\s+", "", actual),
                    re.sub(r"\s+", "", value),
                )

    def test_homepage_profile_contact_uses_primary_interaction_color(self):
        contact_rule = compiled_css_cascade_rule(
            self.css, ".profile .more-info a"
        )

        self.assertEqual(
            contact_rule.get("color"), "var(--global-theme-color)"
        )

    def test_bold_text_inside_links_inherits_link_color(self):
        linked_emphasis_rule = compiled_css_cascade_rule(self.css, "a strong")

        self.assertEqual(linked_emphasis_rule.get("color"), "inherit")

    def test_about_links_both_record_tracks_with_plain_labels(self):
        homepage_html = (SITE / "index.html").read_text(encoding="utf-8")

        self.assertRegex(
            homepage_html,
            r'<a href="https://ldbcouncil.org/benchmarks/snb/interactive/2024-09-16-graph-engine-service-sf300/"[^>]*>'
            r'Declarative, 2024</a>',
        )
        self.assertRegex(
            homepage_html,
            r'<a href="https://ldbcouncil.org/benchmarks/snb/interactive/2025-12-01-graph-engine-service-sf300/"[^>]*>'
            r'Imperative, 2025</a>',
        )

    def test_systems_content_links_share_about_underline_affordance(self):
        expected = {
            "text-decoration-line": "underline",
            "text-decoration-thickness": "1px",
            "text-decoration-color": "color-mix(in srgb,currentColor 45%,transparent)",
            "text-underline-offset": ".16em",
            "text-decoration-skip-ink": "auto",
        }
        for selector in (
            ".post article .projects .system-entry-paper-links a",
            ".post .system-research .research-paper-actions a",
        ):
            rule = compiled_css_rule(self.css, selector)
            with self.subTest(selector=selector):
                for property_name, value in expected.items():
                    self.assertEqual(
                        re.sub(r"\s+", "", rule.get(property_name, "")),
                        re.sub(r"\s+", "", value),
                    )

        title_rule = compiled_css_cascade_rule(
            self.css, ".projects .system-entry-title-link"
        )
        self.assertEqual(title_rule.get("text-decoration"), "none")

    def test_about_tagline_uses_refined_scale(self):
        tagline_rule = compiled_css_rule(self.css, ".about-tagline")
        self.assertEqual(
            re.sub(r"\s+", "", tagline_rule.get("font-size", "")),
            "clamp(.98rem,1.75vw,1.12rem)",
        )
        self.assertEqual(tagline_rule.get("font-weight"), "400")
        self.assertEqual(tagline_rule.get("line-height"), "1.22")
        self.assertEqual(tagline_rule.get("letter-spacing"), "-0.02em")
        html = (SITE / "index.html").read_text(encoding="utf-8")
        profile = re.search(r'<aside class="about-hero-profile".*?</aside>', html, re.S).group()
        self.assertIn('Chasing <em>recursive self-improvement.</em>', profile)
        self.assertLess(profile.index('<img'), profile.index('about-tagline'))
        self.assertEqual(tagline_rule.get("text-align"), "center")

    def test_site_body_uses_regular_weight(self):
        body_rule = compiled_css_cascade_rule(self.css, "body")

        self.assertEqual(body_rule.get("font-weight"), "400")

    def test_table_prose_uses_regular_weight(self):
        table_cell_rule = compiled_css_cascade_rule(self.css, "table td")

        self.assertEqual(table_cell_rule.get("font-weight"), "400")

    def test_system_index_titles_use_regular_weight(self):
        title_rule = compiled_css_cascade_rule(
            self.css, ".projects .system-entry-title"
        )

        self.assertEqual(title_rule.get("font-weight"), "400")

    def test_system_metadata_uses_about_editorial_hierarchy(self):
        meta_rule = compiled_css_rule(self.css, ".projects .system-entry-meta")
        self.assertEqual(meta_rule.get("font-size"), ".94rem")
        self.assertEqual(meta_rule.get("line-height"), "1.62")

        label_rule = compiled_css_rule(
            self.css, ".projects .system-entry-meta-label"
        )
        expected_label = {
            "color": "var(--global-section-accent-color)",
            "font-size": ".75rem",
            "font-weight": "600",
            "letter-spacing": ".015em",
            "line-height": "1.45",
            "text-transform": "uppercase",
        }
        for property_name, value in expected_label.items():
            with self.subTest(property_name=property_name):
                self.assertEqual(label_rule.get(property_name), value)

        core_idea_rule = compiled_css_rule(
            self.css,
            ".projects .system-entry-core-idea .system-entry-meta-content",
        )
        self.assertEqual(
            core_idea_rule.get("color"), "var(--global-text-color)"
        )

        research_link_rule = compiled_css_rule(
            self.css, ".projects .system-entry-paper-links a"
        )
        self.assertEqual(
            research_link_rule.get("color"), "var(--global-theme-color)"
        )
        self.assertEqual(research_link_rule.get("font-weight"), "500")

        separator_rule = compiled_css_rule(
            self.css, ".projects .system-entry-link-separator"
        )
        self.assertEqual(
            separator_rule.get("color"), "var(--global-text-color-light)"
        )

    def test_systems_and_writing_share_editorial_list_typography(self):
        expected_titles = {
            "font-size": "1.55rem",
            "font-weight": "400",
            "line-height": "1.3",
        }
        expected_narratives = {
            "font-size": "1rem",
            "font-weight": "400",
            "line-height": "1.68",
            "color": "var(--global-text-color)",
        }

        for selector in (
            ".projects .system-entry-title",
            ".blog-index .blog-post-title",
        ):
            rule = compiled_css_rule(self.css, selector)
            with self.subTest(selector=selector):
                for property_name, value in expected_titles.items():
                    self.assertEqual(rule.get(property_name), value)

                responsive_rule = compiled_css_cascade_rule(self.css, selector)
                self.assertEqual(responsive_rule.get("font-size"), "1.35rem")

        for selector in (
            ".projects .system-entry-narrative",
            ".blog-index .blog-post-description",
        ):
            rule = compiled_css_cascade_rule(self.css, selector)
            with self.subTest(selector=selector):
                for property_name, value in expected_narratives.items():
                    self.assertEqual(rule.get(property_name), value)

        forbidden_modifier_properties = {
            ".projects .system-entry--primary .system-entry-title": {"font-size"},
            ".projects .system-entry--earlier .system-entry-title": {"font-size"},
            ".projects .system-entry--primary .system-entry-narrative": {
                "color",
                "font-size",
            },
        }
        for selector, forbidden_properties in forbidden_modifier_properties.items():
            rule = compiled_css_optional_cascade_rule(self.css, selector)
            with self.subTest(selector=selector):
                self.assertTrue(forbidden_properties.isdisjoint(rule))

    def test_structural_labels_use_mandarin_accent(self):
        for selector in (
            ".blog-index .blog-section-label",
            ".publications h2.bibliography",
            ".research-thread-label",
            ".essay-page .essay-sidebar-label",
        ):
            rule = compiled_css_cascade_rule(self.css, selector)
            with self.subTest(selector=selector):
                self.assertEqual(
                    rule.get("color"),
                    "var(--global-section-accent-color)",
                )

    def test_publication_years_share_rows_with_their_lists(self):
        publications_html = (SITE / "publications" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertRegex(
            publications_html,
            r'<h2 class="bibliography">2026</h2>\s*'
            r'<ol class="bibliography">',
        )

        grid_rule = compiled_css_rule(self.css, ".publications")
        self.assertEqual(grid_rule.get("display"), "grid")
        self.assertEqual(
            re.sub(
                r"\s+",
                "",
                grid_rule.get("grid-template-columns", ""),
            ),
            "6remminmax(0,1fr)",
        )
        self.assertEqual(grid_rule.get("column-gap"), "2rem")

        year_rule = compiled_css_rule(
            self.css, ".publications h2.bibliography"
        )
        list_rule = compiled_css_rule(
            self.css, ".publications ol.bibliography"
        )
        self.assertEqual(year_rule.get("grid-column"), "1")
        self.assertEqual(list_rule.get("grid-column"), "2")
        self.assertEqual(year_rule.get("font-size"), ".882rem")
        self.assertEqual(year_rule.get("letter-spacing"), ".015em")
        self.assertEqual(year_rule.get("line-height"), "1.45")
        self.assertEqual(year_rule.get("margin"), "2.35rem 0 0")
        self.assertEqual(list_rule.get("margin"), year_rule.get("margin"))
        self.assertEqual(year_rule.get("padding"), ".8rem 0 0")
        self.assertEqual(list_rule.get("padding"), year_rule.get("padding"))
        self.assertEqual(
            list_rule.get("border-top"), year_rule.get("border-top")
        )
        self.assertEqual(list_rule.get("min-width"), "0")

        responsive_grid_rule = compiled_css_cascade_rule(
            self.css, ".publications"
        )
        self.assertEqual(
            re.sub(
                r"\s+",
                "",
                responsive_grid_rule.get("grid-template-columns", ""),
            ),
            "minmax(0,1fr)",
        )
        self.assertEqual(responsive_grid_rule.get("column-gap"), "0")

        responsive_year_rule = compiled_css_cascade_rule(
            self.css, ".publications h2.bibliography"
        )
        responsive_list_rule = compiled_css_cascade_rule(
            self.css, ".publications ol.bibliography"
        )
        self.assertEqual(responsive_year_rule.get("grid-column"), "1")
        self.assertEqual(responsive_year_rule.get("margin"), "2rem 0 0")
        self.assertEqual(responsive_list_rule.get("grid-column"), "1")
        self.assertEqual(responsive_list_rule.get("margin"), "0")
        self.assertEqual(responsive_list_rule.get("border-top"), "0")

    def test_theme_toggle_has_descriptive_accessible_name(self):
        theme_toggle = next(
            button
            for button in self.homepage.buttons
            if button.get("id") == "light-toggle"
        )

        self.assertEqual(
            theme_toggle.get("aria-label"), "Change color theme"
        )

    def test_homepage_profile_contact_uses_primary_interaction_color(self):
        contact_rule = compiled_css_cascade_rule(
            self.css, ".profile .more-info a"
        )

        self.assertEqual(
            contact_rule.get("color"), "var(--global-theme-color)"
        )

    def test_theme_toggle_has_descriptive_accessible_name(self):
        theme_toggle = next(
            button
            for button in self.homepage.buttons
            if button.get("id") == "light-toggle"
        )

        self.assertEqual(
            theme_toggle.get("aria-label"), "Change color theme"
        )

    def test_owned_identity_links_are_followable(self):
        anchors_by_href = {
            anchor.get("href"): anchor
            for anchor in self.homepage.anchors
            if anchor.get("href") in IDENTITY_URLS
        }
        self.assertEqual(set(anchors_by_href), IDENTITY_URLS)

        for href, anchor in anchors_by_href.items():
            with self.subTest(href=href):
                rel_tokens = anchor.get("rel", "").split()
                self.assertNotIn("nofollow", rel_tokens)

    def test_blog_posts_embed_an_identifiable_author(self):
        for relative_path in BLOG_POST_PATHS:
            page = parse_page(SITE / relative_path)
            self.assertEqual(len(page.json_ld), 1)
            schema = json.loads(page.json_ld[0])
            author = schema["author"]

            with self.subTest(path=relative_path):
                self.assertEqual(schema["@type"], "BlogPosting")
                self.assertEqual(author["@id"], PERSON_ID)
                self.assertEqual(author.get("@type"), "Person")
                self.assertEqual(author.get("name"), "Hao Zhang")
                self.assertEqual(author.get("url"), "https://h20zhang.github.io/")

    def test_archives_and_standard_pages_are_not_blog_posts(self):
        for relative_path in (
            Path("blog/2026/index.html"),
            Path("projects/index.html"),
        ):
            page = parse_page(SITE / relative_path)
            self.assertEqual(len(page.json_ld), 1)
            schema = json.loads(page.json_ld[0])
            og_type = next(
                meta.get("content")
                for meta in page.metas
                if meta.get("property") == "og:type"
            )

            with self.subTest(path=relative_path):
                self.assertEqual(schema["@type"], "WebPage")
                self.assertEqual(og_type, "website")

    def test_homepage_selected_publications_show_paper_figures(self):
        html = (SITE / "index.html").read_text(encoding="utf-8")
        section = homepage_section(html, "selected-publications")
        cards = re.findall(r'<li class="featured-paper"[^>]*>(.*?)</li>', section, re.DOTALL)
        self.assertGreaterEqual(len(cards), 3)
        for card in cards:
            with self.subTest(card=visible_text(card)[:40]):
                self.assertIn('class="featured-paper-venue"', card)
                image = re.search(r'<img\b[^>]*src="([^"]+)"[^>]*>', card)
                self.assertIsNotNone(image)
                self.assertTrue((SITE / image.group(1).lstrip("/")).is_file())
                self.assertRegex(image.group(0), r'alt="[^"]{20,}"')
                self.assertIn("data-zoomable", image.group(0))
                self.assertGreaterEqual(card.count("<p>"), 2)

    def test_long_pages_list_their_sections(self):
        pages = {
            Path("blog/2026/next-gen-agent-en/index.html"): 'class="essay-toc"',
            Path("projects/1_autoia/index.html"): 'class="system-page-toc"',
            Path("projects/2_tqex/index.html"): 'class="system-page-toc"',
            Path("projects/3_ges/index.html"): 'class="system-page-toc"',
            Path("projects/4_database_graph_systems/index.html"): 'class="system-page-toc"',
            Path("projects/ubase/index.html"): 'class="system-page-toc"',
            Path("projects/sema/index.html"): 'class="system-page-toc"',
        }
        for relative_path, marker in pages.items():
            html = (SITE / relative_path).read_text(encoding="utf-8")
            toc = html.split(marker, 1)[1].split("</nav>", 1)[0]
            with self.subTest(path=str(relative_path)):
                self.assertGreaterEqual(toc.count('class="toc-entry'), 3)

    def test_system_detail_pages_have_highlights_and_open_threads(self):
        for slug in ("1_autoia", "2_tqex", "3_ges", "4_database_graph_systems", "ubase", "sema"):
            html = (SITE / "projects" / slug / "index.html").read_text(encoding="utf-8")
            with self.subTest(slug=slug):
                self.assertIn('class="system-highlights"', html)
                self.assertEqual(html.count('class="system-highlight-card"'), 3)
                self.assertIn('<details class="research-paper" open>', html)

    def test_systems_index_keeps_full_descriptions(self):
        html = (SITE / "projects" / "index.html").read_text(encoding="utf-8")
        self.assertIn("audited #1 LDBC SNB Interactive results on both benchmark tracks", html)

    def test_homepage_presents_named_systems(self):
        self.assertEqual(self.homepage.selected_systems_items, 4)
        highlights = self.homepage.selected_systems_text
        self.assertNotIn("Independent Research", highlights)
        self.assertIn("Selected Systems", highlights)
        names = ("AutoIA @ ByteDance", "GES @ Huawei", "SEMA", "TQEX @ Huawei")
        for name in names:
            self.assertIn(name, highlights)
        positions = [highlights.index(name) for name in names]
        self.assertEqual(positions, sorted(positions))
        html = (SITE / "index.html").read_text(encoding="utf-8")
        systems = homepage_section(html, "selected-systems")
        self.assertIn('href="/projects/1_autoia/">AutoIA @ ByteDance</a>', systems)
        self.assertNotIn("Huawei-era systems", highlights)
        self.assertNotIn("UBASE", highlights)
        for claim in (
            "Autonomous Research Platform",
            "Large-Scale Graph Database",
            "LLM-Powered Semantic Query Engine",
            "Hardware-Portable Query Processing",
            "I founded and lead AutoIA",
            "Volcano Engine ContextSearch uses AutoIA to test and refine retrieval strategies",
            "built its factorized query engine from scratch",
            "hundreds of billions of edges",
            "#1 rankings on both LDBC SNB Interactive tracks",
            "2–10× speedups",
            "26 semantic queries",
            "I led the research behind TQEX",
            "NVIDIA GPUs, AMD GPUs, and Apple silicon",
            "12.2× speedup over DuckDB",
            "22.7× over HeavyDB",
            "supported TPC-H SF100 queries",
        ):
            with self.subTest(claim=claim):
                self.assertIn(claim, highlights)
        self.assertNotIn("three evaluated baselines", highlights)

    def test_homepage_uses_cycling_profile_photo(self):
        cycling_images = [
            image
            for image in self.homepage.images
            if image.get("src", "").split("?", 1)[0].endswith(
                "/assets/img/homepage-cycling.jpeg"
            )
        ]
        self.assertEqual(len(cycling_images), 1)
        self.assertEqual(
            cycling_images[0].get("alt"),
            "Hao Zhang cycling on the Tianfu Greenway",
        )

    def test_homepage_photo_width_at_desktop_and_mobile_breakpoints(self):
        desktop = compiled_css_rule(self.css, ".about-hero-profile")
        mobile = compiled_css_cascade_rule(self.css, ".about-hero-profile")
        self.assertEqual(desktop.get("max-width"), "340px")
        self.assertEqual(mobile.get("max-width"), "320px")
        self.assertNotIn(".about-page .about-hero-profile", self.css)
        hero = compiled_css_rule(self.css, ".about-hero")
        self.assertEqual(
            re.sub(r"\s+", "", hero.get("grid-template-columns", "")),
            "minmax(0,1fr)minmax(272px,32%)",
        )

    def test_homepage_full_bleed_sections_do_not_use_scrollbar_width(self):
        rule = compiled_css_rule(self.css, ".about-section")

        self.assertEqual(
            rule.get("background-color"), "var(--about-section-background)"
        )
        self.assertEqual(rule.get("clip-path"), "inset(0 -100vmax)")
        self.assertEqual(
            rule.get("box-shadow"),
            "0 0 0 100vmax var(--about-section-background)",
        )
        self.assertNotIn(".about-section::before", self.css)

    def test_long_text_uses_regular_weight_readability_styles(self):
        expected = {
            ".about-intro": {
                "font-size": "1rem",
                "font-weight": "400",
                "line-height": "1.58",
            },
            ".about-section-content": {
                "font-size": ".94rem",
                "font-weight": "400",
                "line-height": "1.58",
            },
            ".publications ol.bibliography li .author": {
                "font-weight": "400",
            },
            ".publications ol.bibliography li .periodical": {
                "font-weight": "400",
            },
        }

        for selector, properties in expected.items():
            rule = compiled_css_rule(self.css, selector)
            with self.subTest(selector=selector):
                for property_name, value in properties.items():
                    self.assertEqual(rule.get(property_name), value)

    def test_tqex_page_links_huawei_affiliated_research_threads(self):
        tqex_path = SITE / "projects" / "2_tqex" / "index.html"
        self.assertTrue(tqex_path.exists(), "TQEX system detail page must be generated")

        tqex_page = parse_page(tqex_path)
        hrefs = {anchor.get("href") for anchor in tqex_page.anchors}
        self.assertTrue(TQEX_PAPERS.issubset(hrefs), TQEX_PAPERS - hrefs)
        self.assertNotIn("/publications/#SIGMOD-26-1", hrefs)

    def test_ges_page_separates_related_huawei_graph_research(self):
        ges_path = SITE / "projects" / "3_ges" / "index.html"
        ges_html = ges_path.read_text(encoding="utf-8")
        ges_page = parse_page(ges_path)
        hrefs = {anchor.get("href") for anchor in ges_page.anchors}

        self.assertIn("Related Huawei graph research", ges_html)
        self.assertTrue(GES_RELATED_GRAPH_PAPERS.issubset(hrefs))
        self.assertTrue(TQEX_PAPERS.isdisjoint(hrefs))

    def test_product_context_links_point_to_product_homepages(self):
        autoia_page = parse_page(SITE / "projects" / "1_autoia" / "index.html")
        ges_page = parse_page(SITE / "projects" / "3_ges" / "index.html")
        autoia_hrefs = {anchor.get("href") for anchor in autoia_page.anchors}
        ges_hrefs = {anchor.get("href") for anchor in ges_page.anchors}

        self.assertTrue(
            any(
                href and href.startswith(
                    "https://www.volcengine.com/product/context-search"
                )
                for href in autoia_hrefs
            )
        )
        self.assertNotIn("https://www.volcengine.com/product/es", autoia_hrefs)
        self.assertNotIn(
            "https://www.volcengine.com/docs/6465/2096539", autoia_hrefs
        )
        self.assertIn("https://www.huaweicloud.com/product/ges.html", ges_hrefs)
        self.assertNotIn(
            "https://support.huaweicloud.com/productdesc-ges/ges_04_0001.html",
            ges_hrefs,
        )

    def test_editorial_typography_uses_four_consistent_roles(self):
        expected = {
            "html": {"font-size": "16px"},
            ".post-description": {"font-size": ".94rem"},
            ".projects .systems-list .systems-group-label": {
                "font-size": "var(--section-title-size)",
                "color": "var(--global-text-color)",
                "font-family": "var(--global-display-font)",
            },
            ".projects .project-card-actions": {"font-size": ".84rem"},
            ".research-thread-label": {"font-size": "var(--meta-size)"},
            ".research-paper-venue": {"font-size": ".84rem"},
            ".research-paper-body": {"font-size": ".94rem"},
            ".cv-editorial .cv-section-title": {
                "font-size": "var(--section-title-size)",
                "color": "var(--global-text-color)",
                "font-family": "var(--global-display-font)",
            },
            ".publications ol.bibliography li .abbr abbr": {"font-size": ".765rem"},
            ".publications ol.bibliography li .title": {"font-size": "1rem"},
            ".publications ol.bibliography li .author": {"font-size": ".912rem"},
            ".cv-editorial .cv-entry-date": {"font-size": ".84rem"},
            ".cv-editorial .cv-entry-highlights": {"font-size": ".94rem"},
            ".publications ol.bibliography li .links .btn": {
                "font-size": ".84rem"
            },
        }

        for selector, properties in expected.items():
            rule = compiled_css_cascade_rule(self.css, selector)
            with self.subTest(selector=selector):
                for property_name, value in properties.items():
                    self.assertEqual(rule.get(property_name), value)

    def test_cv_page_is_not_published(self):
        self.assertFalse((SITE / "cv" / "index.html").exists())
        exp_html = (SITE / "experience" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<title>Experience | Hao Zhang</title>", exp_html)
        for item in (
            "ByteDance",
            "Huawei",
            "Architect &amp; Research Scientist",
            "Beijing &amp; Shanghai, China",
            "exploratory R&amp;D through production deployment",
            "Huawei Ascend NPUs",
            "autonomous research on agent harnesses",
            "139,411.14 throughput",
            "40,347.04 throughput",
        ):
            self.assertIn(item, exp_html)
        self.assertNotIn("system delivery", exp_html)
        self.assertNotIn('id="education"', exp_html)
        self.assertNotIn("Wuhan University", exp_html)

    def test_systems_page_lists_systems_not_affiliation_buckets(self):
        systems_html = (SITE / "projects" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn("<title>Systems | Hao Zhang</title>", systems_html)
        for label in ("Agent harnesses &amp; retrieval", "Semantic SQL &amp; graph databases",
                      "Hardware-accelerated engines", "Distributed analytics"):
            self.assertIn(f">{label}<", systems_html)
        for system in (
            "AutoIA @ ByteDance", "UBASE @ ByteDance", "SEMA", "Vora", "GES @ Huawei", "TQEX @ Huawei", "TGraph @ Huawei",
            "TenGraph @ Huawei", "SeccoSQL @ CUHK", "DISC @ CUHK", "Crystal @ CUHK",
        ):
            self.assertIn(system, visible_text(systems_html))
        for excluded in ("DocNavRAG", "VeloANN", "SQLVec", "RW-TTT"):
            self.assertNotIn(excluded, systems_html)
        self.assertNotIn("Independent Research", systems_html)
        self.assertNotIn("Research &amp; Systems", systems_html)
        self.assertNotIn("Research threads", systems_html)
        self.assertNotIn("system-entry-research", systems_html)

        # Keep existing detail URLs and paper-attribution boundaries intact.
        for detail_path in (
            "5_independent_research", "1_autoia", "2_tqex", "3_ges",
            "4_database_graph_systems",
        ):
            detail_html = (
                SITE / "projects" / detail_path / "index.html"
            ).read_text(encoding="utf-8")
            with self.subTest(detail_path=detail_path):
                self.assertIn("Research Threads", detail_html)

    def test_independent_papers_are_separate_from_autoia(self):
        independent_page = parse_page(
            SITE / "projects" / "5_independent_research" / "index.html"
        )
        independent_hrefs = {a.get("href") for a in independent_page.anchors}
        expected = {
            "/publications/#VLDB-26-2",
            "/publications/#Arxiv-26-4",
            "/publications/#SIGMOD-26-1",
        }
        self.assertTrue(expected.issubset(independent_hrefs))
        autoia_page = parse_page(SITE / "projects" / "1_autoia" / "index.html")
        autoia_hrefs = {a.get("href") for a in autoia_page.anchors}
        self.assertTrue(expected.isdisjoint(autoia_hrefs))
        self.assertIn("/publications/#Arxiv-26-3", autoia_hrefs)
        self.assertNotIn("/publications/#COLM-26", autoia_hrefs)

    def test_writing_index_uses_a_flat_editorial_entry(self):
        writing_html = (SITE / "blog" / "index.html").read_text(
            encoding="utf-8"
        )

        self.assertIn("<h1>Writing</h1>", writing_html)
        self.assertIn("<title>Writing | Hao Zhang</title>", writing_html)
        self.assertIn('<h2 class="blog-section-label">Essays</h2>', writing_html)
        self.assertIn('class="blog-translation-link"', writing_html)
        self.assertNotIn("blog-year-chip", writing_html)
        self.assertNotIn("blog-tag-chips", writing_html)
        self.assertNotIn("#RAG", writing_html)
        self.assertNotIn("#Information Architecture", writing_html)
        self.assertFalse((SITE / "blog" / "tag" / "rag" / "index.html").exists())
        self.assertFalse(
            (SITE / "blog" / "tag" / "information-architecture" / "index.html").exists()
        )
        self.assertTrue(
            (SITE / "blog" / "tag" / "agent-infrastructure" / "index.html").exists()
        )
        self.assertTrue(
            (SITE / "blog" / "tag" / "knowledge-organization" / "index.html").exists()
        )

        entry_rule = compiled_css_rule(self.css, ".blog-index .blog-post-entry")
        self.assertEqual(entry_rule.get("background"), "rgba(0,0,0,0)")
        self.assertEqual(entry_rule.get("border-radius"), "0")
        self.assertNotIn("box-shadow", entry_rule)

    def test_publication_controls_use_descriptive_labels(self):
        publications_html = (SITE / "publications" / "index.html").read_text(
            encoding="utf-8"
        )

        self.assertNotIn("Full List", publications_html)
        self.assertIn(">Abstract</button>", publications_html)
        self.assertIn(">Figure</button>", publications_html)
        self.assertIn(">BibTeX</button>", publications_html)
        self.assertIn('type="button" aria-expanded="false"', publications_html)
        self.assertIn('aria-controls="ICDE-26-abstract"', publications_html)
        self.assertIn('id="ICDE-26-abstract" hidden', publications_html)
        self.assertIn('aria-controls="VLDB-26-2-figure"', publications_html)
        self.assertIn('id="VLDB-26-2-figure" hidden', publications_html)
        self.assertNotIn('class="preview ', publications_html)
        self.assertNotIn('<a class="abstract btn', publications_html)
        self.assertNotIn('<a class="bibtex btn', publications_html)
        self.assertIn('placeholder="Search by title, author, venue, or year…"', publications_html)

        button_rule = compiled_css_rule(
            self.css, ".publications ol.bibliography li .links .btn"
        )
        self.assertEqual(button_rule.get("font-size"), ".84rem")

    def test_homepage_surfaces_links_and_connect_in_hero(self):
        homepage_html = (SITE / "index.html").read_text(encoding="utf-8")
        hero = re.search(
            r'<section class="about-hero".*?</section>',
            homepage_html, re.DOTALL
        )
        self.assertIsNotNone(hero)
        for label in ("Email", "Google Scholar", "GitHub", "LinkedIn"):
            self.assertIn(f"<span>{label}</span>", hero.group())
        self.assertIn('id="collaboration-internship"', hero.group())
        self.assertIn("zhanghaowuda12", hero.group())

        profile = re.search(
            r'<aside class="about-hero-profile".*?</aside>',
            homepage_html, re.DOTALL
        )
        self.assertIsNotNone(profile)
        self.assertNotIn('class="more-info"', profile.group())
        self.assertNotIn("mailto:", profile.group())
        self.assertNotIn('class="about-hero-actions"', homepage_html)
        self.assertIn('<span class="about-chinese-name" lang="zh-Hans">张颢</span>', hero.group())
        self.assertIn("The Chinese University of Hong Kong (CUHK)", hero.group())
        self.assertIn("Prof. Jeffrey Xu Yu", hero.group())
        self.assertIn("Prof. Hong Cheng", hero.group())
        self.assertNotIn('class="about-footer-social', homepage_html)

    def test_desktop_navigation_renders_left_sidebar_shell(self):
        for relative_path in (
            Path("index.html"),
            Path("publications/index.html"),
            Path("projects/index.html"),
            Path("experience/index.html"),
            Path("blog/index.html"),
        ):
            html = (SITE / relative_path).read_text(encoding="utf-8")
            with self.subTest(path=str(relative_path)):
                self.assertIn("navbar-expand-lg", html)
                self.assertIn('class="site-shell-main"', html)
                self.assertIn('class="toggle-container sidebar-footer-item"', html)
                nav = re.search(r'<nav id="navbar".*?</nav>', html, re.DOTALL).group()
                for route, label in (("/", "About"), ("/publications/", "Publications"),
                                     ("/projects/", "Systems"), ("/experience/", "Experience"),
                                     ("/blog/", "Writing")):
                    link = re.search(rf'<a class="nav-link" href="{route}">(.*?)</a>', nav, re.DOTALL)
                    self.assertIsNotNone(link, route)
                    self.assertIn('<svg class="nav-icon"', link.group(1))
                    self.assertIn('aria-hidden="true"', link.group(1))
                    self.assertIn(f'<span class="nav-label">{label}</span>', link.group(1))
                self.assertNotIn("sidebar-quick-links", html)
                self.assertNotIn("sidebar-brand-role", html)
                self.assertNotIn("sidebar-brand-cn", html)
                self.assertNotIn("sidebar-tetris", html)
        home_html = (SITE / "index.html").read_text(encoding="utf-8")
        self.assertIn("is-home", home_html)
        self.assertEqual(compiled_css_rule(self.css, ".site-shell-main")["margin-left"], "var(--nav-rail)")
        self.assertNotIn("#navbar.navbar:hover", self.css)
        self.assertNotIn("#navbar.navbar:focus-within", self.css)
        self.assertIn(".nav-link:hover .nav-label", self.css)
        self.assertIn(".nav-link:focus-visible .nav-label", self.css)
        progress_js = (SITE / "assets" / "js" / "progress-bar.js").read_text(encoding="utf-8")
        self.assertIn("(min-width: 992px)", progress_js)


if __name__ == "__main__":
    unittest.main()
