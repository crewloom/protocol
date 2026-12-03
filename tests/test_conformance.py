import json
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from crewloom_protocol import (
    REQUIRED_FIELDS,
    ProtocolParseError,
    check_protocol,
    parse_protocol,
    run_check,
)

CONF = ROOT / "conformance"
EXPECTED = json.loads((CONF / "expected.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / "schema" / "protocol.schema.json").read_text(encoding="utf-8"))


def schema_errors(value, schema, root=None):
    """Small validator for the subset of JSON Schema used by protocol.schema.json."""
    root = root or schema
    if schema is True:
        return []
    if schema is False:
        return ["not allowed"]
    if "$ref" in schema:
        node = root
        for part in schema["$ref"].lstrip("#/").split("/"):
            node = node[part]
        return schema_errors(value, node, root)
    errs = []
    t = schema.get("type")
    if t == "object":
        if not isinstance(value, dict):
            return ["not an object"]
        for key in schema.get("required", []):
            if key not in value:
                errs.append(f"missing {key}")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            errs += [f"unexpected {k}" for k in value if k not in props]
        for k, v in value.items():
            if k in props:
                errs += [f"{k}: {e}" for e in schema_errors(v, props[k], root)]
    elif t == "array":
        if not isinstance(value, list):
            return ["not an array"]
        if len(value) < schema.get("minItems", 0):
            errs.append("too few items")
        for item in value:
            errs += schema_errors(item, schema["items"], root)
    elif t == "string":
        if not isinstance(value, str):
            return ["not a string"]
        if len(value) < schema.get("minLength", 0):
            errs.append("too short")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errs.append("pattern mismatch")
    elif t == "integer":
        if not isinstance(value, int) or isinstance(value, bool):
            return ["not an integer"]
        if value < schema.get("minimum", value):
            errs.append("below minimum")
    if "enum" in schema and value not in schema["enum"]:
        errs.append("not in enum")
    if "const" in schema and value != schema["const"]:
        errs.append("not const")
    for sub in schema.get("allOf", []):
        cond = sub.get("if")
        if cond is None:
            errs += schema_errors(value, sub, root)
        elif not schema_errors(value, cond, root):
            errs += schema_errors(value, sub.get("then", True), root)
    return errs


def evaluate(path):
    text = (CONF / path).read_text(encoding="utf-8")
    try:
        proto = parse_protocol(text)
    except ProtocolParseError as err:
        return "parse_error", str(err), None
    problems = check_protocol(proto)
    if problems:
        return "incomplete", "; ".join(problems), proto
    return "ok", "", proto


class ConformanceTests(unittest.TestCase):
    def test_every_fixture_is_listed(self):
        on_disk = {
            str(p.relative_to(CONF)).replace("\\", "/")
            for d in ("valid", "invalid")
            for p in (CONF / d).glob("*.md")
        }
        self.assertEqual(on_disk, set(EXPECTED))

    def test_fixtures(self):
        for path, want in EXPECTED.items():
            with self.subTest(path):
                result, detail, _ = evaluate(path)
                self.assertEqual(result, want["result"], detail)
                if "contains" in want:
                    self.assertIn(want["contains"], detail)

    def test_schema_agrees_with_library(self):
        """The schema covers form only. A complete protocol must pass it; the
        cases marked "schema": "rejects" must fail it. Rules the schema cannot
        express (phase order, step references) are checked by check_protocol."""
        for path, want in EXPECTED.items():
            if want["result"] == "parse_error":
                continue
            with self.subTest(path):
                _, _, proto = evaluate(path)
                errs = schema_errors(proto.to_dict(), SCHEMA)
                if want["result"] == "ok":
                    self.assertEqual(errs, [])
                if want.get("schema") == "rejects":
                    self.assertTrue(errs)

    def test_schema_required_matches_core_fields(self):
        self.assertEqual(tuple(SCHEMA["required"]), REQUIRED_FIELDS)


class CheckFieldTests(unittest.TestCase):
    def test_run_check_ok(self):
        _, _, proto = evaluate("valid/with-optional-fields.md")
        res = run_check(proto)
        self.assertTrue(res.ran and res.ok)
        self.assertEqual(res.exit_code, 0)

    def test_run_check_without_check_field_does_not_run(self):
        _, _, proto = evaluate("valid/minimal.md")
        res = run_check(proto)
        self.assertFalse(res.ran)
        self.assertFalse(res.ok)

    def test_run_check_failure_and_missing_command(self):
        _, _, proto = evaluate("valid/with-optional-fields.md")
        bad = type(proto)(**{**proto.__dict__, "check": "python3 -c 'import sys; sys.exit(3)'"})
        res = run_check(bad)
        self.assertTrue(res.ran)
        self.assertFalse(res.ok)
        self.assertEqual(res.exit_code, 3)
        gone = type(proto)(**{**proto.__dict__, "check": "no-such-command-xyz"})
        self.assertFalse(run_check(gone).ok)

    def test_no_shell_interpretation(self):
        _, _, proto = evaluate("valid/with-optional-fields.md")
        p = type(proto)(**{**proto.__dict__, "check": "echo hi && false"})
        res = run_check(p)
        self.assertTrue(res.ok)  # echo printed 'hi && false'; no shell ran '&&'


if __name__ == "__main__":
    unittest.main()
