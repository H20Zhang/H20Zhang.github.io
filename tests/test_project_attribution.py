"""Keep paper attribution independent of the system-oriented index layout."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
INDEPENDENT_URL = "/projects/5_independent_research/"
INDEPENDENT_PAPERS = {"Arxiv-26-4", "VLDB-26-2", "SIGMOD-26-1"}
PROJECTS = {
    "1_autoia": ("AutoIA @ ByteDance", "bytedance", {"Arxiv-26-3", "Submitted-26-IGMem", "Submitted-26-GATOR"}),
    "2_tqex": ("TQEX @ Huawei", "huawei", {"SIGMOD-26-2", "VLDB-24", "SIGMOD-25-2"}),
    "3_ges": ("GES @ Huawei", "huawei", {
        "SIGMOD-25-1", "VLDB-25", "SIGMOD-25-3", "VLDB-26",
        "ICDE-24-1", "ICDE-24-2", "DASFAA-25",
    }),
    "4_database_graph_systems": (
        "Database & Graph Research Systems @ CUHK", "cuhk",
        {"SIGMOD-22-1", "VLDB-20", "VLDB-18"},
    ),
    "5_independent_research": ("Independent Research", "independent", INDEPENDENT_PAPERS),
    "6_ubase": ("UBASE @ ByteDance", "bytedance", {"ATC-26", "Arxiv-26-2"}),
    "7_sema": ("SEMA", "independent", {"VLDB-26-2", "COLM-26"}),
}


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def paper_ids(text):
    return set(re.findall(r"/publications/#([A-Za-z0-9-]+)", text))


class ProjectAttributionContractTest(unittest.TestCase):
    def test_homepage_leads_with_current_focus_and_named_systems(self):
        page = read("_pages/about.md")
        focus = page.split('aria-labelledby="current-focus"', 1)[1].split("</section>", 1)[0]
        systems = page.split('aria-labelledby="selected-systems"', 1)[1].split("</section>", 1)[0]
        self.assertIn("AutoIA", focus)
        self.assertIn("/projects/1_autoia/", focus)
        for name in ("GES @ Huawei", "SEMA", "TQEX @ Huawei"):
            self.assertIn(name, systems)
        self.assertIn('href="/projects/1_autoia/">AutoIA @ ByteDance</a>', systems)
        self.assertLess(systems.index("AutoIA @ ByteDance"), systems.index("GES @ Huawei"))
        self.assertNotIn("UBASE", systems)
        self.assertIn('href="/projects/sema/"', systems)
        self.assertNotIn(INDEPENDENT_URL, page)
        self.assertNotIn("is the platform for this work", page)

    def test_autoia_connects_autonomous_research_to_agent_harnesses(self):
        homepage = read("_pages/about.md")
        detail = read("_projects/1_autoia.md")
        catalog = read("_data/systems_catalog.yml")
        self.assertIn("**Context and Memory for Long-Horizon Agents.**", homepage)
        for page in (homepage, detail):
            self.assertIn("A Platform for Autonomous Research", page)
            self.assertIn("**extensible semantic data infrastructure**", page)
        self.assertIn("Autonomous Research for Agent Harnesses and Data Systems", homepage)
        self.assertIn("whether the systems agents develop can, in turn, make them better researchers", homepage)
        self.assertIn("evolve their own harnesses", detail)
        for section in ("Semantic data infrastructure", "Profiling and verification", "Autonomous experimentation"):
            with self.subTest(section=section):
                self.assertIn(f"## {section}", detail)
        self.assertIn("## Roadmap", detail)
        self.assertNotIn("Harness evolution (longer term)", detail)
        self.assertNotIn("not a claim", detail)
        self.assertIn("manage context, build tools, and develop reusable skills", catalog)
        self.assertIn("changes to memory, tools, or skills", homepage)
        for page in (homepage, catalog):
            self.assertIn("controlled experiments", page)

    def test_catalog_selection_is_explicit_not_inferred_from_affiliation(self):
        page = read("_pages/projects.md")
        self.assertIn("title: Systems", page)
        self.assertIn("site.data.systems_catalog", page)
        self.assertNotIn('where: "project_group"', page)
        self.assertNotIn("project.importance ==", page)
        catalog = read("_data/systems_catalog.yml")
        self.assertNotIn("name: Independent Research", catalog)
        for name in ("AutoIA", "SEMA", "UBASE", "TGraph", "TenGraph", "SeccoSQL", "DISC", "Crystal"):
            self.assertIn(f"name: {name}\n", catalog)
        self.assertNotIn("name: RW-TTT\n", catalog)

    def test_paper_associations_match_reviewed_project_boundaries(self):
        overview = read("_data/systems_overview.yml")
        for slug, (title, group, expected) in PROJECTS.items():
            with self.subTest(project=slug):
                path = ROOT / "_projects" / f"{slug}.md"
                self.assertTrue(path.exists())
                page = path.read_text(encoding="utf-8")
                self.assertIn(f"project_group: {group}", page)
                self.assertEqual(paper_ids(page), expected)
                block = re.search(
                    rf'^"{re.escape(title)}":\n(.*?)(?=^"|\Z)',
                    overview, re.MULTILINE | re.DOTALL,
                )
                self.assertIsNotNone(block, title)
                self.assertTrue(paper_ids(block.group(1)).issubset(expected))
                self.assertNotIn("Huawei-era", page)
        self.assertNotIn("/publications/#COLM-26", overview)

    def test_research_details_are_not_limited_to_systems_category(self):
        layout = read("_layouts/page.liquid")
        self.assertIn("{% if page.research_support %}", layout)
        self.assertNotIn("{% if page.category == 'systems' %}", layout)
        self.assertIn("{% include system_research_details.liquid %}", layout)

    def test_legacy_independent_research_page_retains_its_content(self):
        path = ROOT / "_projects/5_independent_research.md"
        self.assertTrue(path.exists())
        page = path.read_text(encoding="utf-8")
        for topic in ("Semantic query processing", "Document retrieval", "Hardware-efficient graph algorithms"):
            self.assertIn(topic, page)
        self.assertIn("academic collaborations", page)
        self.assertIn("Longer-term exploration", page)
        self.assertIn("multi-agent and human–agent collaboration", page)


if __name__ == "__main__":
    unittest.main()
