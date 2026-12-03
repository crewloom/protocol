import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from crewloom_protocol import (
    check_protocol,
    parse_protocol,
    route,
    run_checks,
    select_protocol,
    validate_composition,
)

CONF = ROOT / "conformance"
COMP = json.loads((CONF / "composition.json").read_text(encoding="utf-8"))


def load(*names):
    out = {}
    for n in names:
        p = parse_protocol((CONF / "composition" / n).read_text(encoding="utf-8"))
        out[p.name] = p
    return out


class Format2Tests(unittest.TestCase):
    def test_research_fixture_fields(self):
        p = parse_protocol((CONF / "valid" / "v2-research.md").read_text(encoding="utf-8"))
        self.assertEqual(p.format, 2)
        self.assertEqual(p.includes["skills"], ("reading",))
        self.assertEqual(p.includes["protocols"], ("sources-check",))
        self.assertEqual([i for i, _ in p.phases], ["intake", "gather"])
        self.assertEqual(p.routing["priority"], 2)
        self.assertEqual(p.checks[0][0], "sources")
        self.assertEqual(check_protocol(p), [])

    def test_format1_file_keeps_v2_names_as_extra(self):
        p = parse_protocol(
            (CONF / "valid" / "v2-format1-ignores-v2-fields.md").read_text(encoding="utf-8")
        )
        self.assertEqual(p.format, 1)
        self.assertEqual(p.includes, {})
        self.assertIn("includes", p.extra)
        self.assertEqual(check_protocol(p), [])

    def test_sample_scientific_research_is_complete(self):
        p = parse_protocol((ROOT / "examples" / "scientific-research.md").read_text(encoding="utf-8"))
        self.assertEqual(check_protocol(p), [])
        self.assertEqual(p.phases[0][0], "intake")

    def test_composition_sets(self):
        for label, spec in COMP["sets"].items():
            with self.subTest(label):
                problems = validate_composition(load(*spec["files"]))
                if not spec["problems_contain"]:
                    self.assertEqual(problems, [])
                for needle in spec["problems_contain"]:
                    self.assertTrue(any(needle in x for x in problems), problems)

    def test_known_names_are_checked_only_when_given(self):
        protos = load("research-example.md", "sources-check.md")
        self.assertEqual(validate_composition(protos), [])
        bad = validate_composition(protos, known_skills={"other"}, known_tools={"web-search"})
        self.assertTrue(any("unknown skill 'reading'" in x for x in bad))
        self.assertFalse(any("web-search" in x for x in bad))

    def test_routing_cases(self):
        protos = load(*COMP["routing"]["files"])
        for case in COMP["routing"]["cases"]:
            with self.subTest(case["request"]):
                chosen, cands = select_protocol(case["request"], protos)
                self.assertEqual(chosen, case["selected"], cands)

    def test_route_lists_candidates_best_first(self):
        protos = load(*COMP["routing"]["files"])
        self.assertEqual(
            route("research: literature review of sources, please check sources", protos)[0],
            "research-example",
        )

    def test_run_checks_runs_check_then_checks(self):
        p = parse_protocol((CONF / "valid" / "v2-research.md").read_text(encoding="utf-8"))
        results = run_checks(p)
        self.assertEqual([lab for lab, _ in results], ["sources"])
        self.assertTrue(all(r.ok for _, r in results))


if __name__ == "__main__":
    unittest.main()
