import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from crewloom_protocol import parse_protocol, check_protocol, ProtocolParseError

SAMPLE = pathlib.Path(__file__).resolve().parents[1] / "examples" / "sample-protocol.md"


class ProtocolTests(unittest.TestCase):
    def test_sample_parses_and_is_complete(self):
        p = parse_protocol(SAMPLE.read_text(encoding="utf-8"))
        self.assertEqual(p.name, "readme-check")
        self.assertEqual(len(p.steps), 3)
        self.assertEqual(check_protocol(p), [])
        self.assertTrue(p.is_advisory)

    def test_missing_field_is_rejected(self):
        text = "```\nname: x-y\ntrigger: t\n```"
        with self.assertRaises(ProtocolParseError) as ctx:
            parse_protocol(text)
        self.assertIn("exit", str(ctx.exception))

    def test_no_block_is_rejected(self):
        with self.assertRaises(ProtocolParseError):
            parse_protocol("# just prose")

    def test_duplicate_field_is_rejected(self):
        text = "```\nname: a-b\nname: c-d\n```"
        with self.assertRaises(ProtocolParseError):
            parse_protocol(text)

    def test_single_step_and_bad_name_reported(self):
        text = (
            "```\nname: Bad Name\ntrigger: t\nsteps:\n  1. only\n"
            "exit: e\non_failure: f\nenforced_by: advisory\nowner: o\n```"
        )
        problems = check_protocol(parse_protocol(text))
        self.assertTrue(any("kebab" in x for x in problems))
        self.assertTrue(any("one step" in x for x in problems))

    def test_continuation_line_joins_previous_step(self):
        text = (
            "```\nname: a-b\ntrigger: t\nsteps:\n  1. first\n     more\n  2. second\n"
            "exit: e\non_failure: f\nenforced_by: advisory\nowner: o\n```"
        )
        self.assertEqual(parse_protocol(text).steps[0], "first more")


if __name__ == "__main__":
    unittest.main()
