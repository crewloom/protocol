import re

from .model import Protocol, STATUS_VALUES, SUPPORTED_FORMATS, INCLUDE_KINDS

_KEBAB = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
_TAG = re.compile(r"^\[([a-z][a-z0-9-]*)\]\s*")
_REF = re.compile(r"\{(skill|tool|plugin|protocol):([a-z][a-z0-9-]*)\}")
_KIND_OF = {"skill": "skills", "tool": "tools", "plugin": "plugins", "protocol": "protocols"}


def step_phase(step: str):
    """Return the phase id a step is tagged with (`[intake] ...`), or None."""
    m = _TAG.match(step)
    return m.group(1) if m else None


def step_references(step: str):
    """Return (kind, name) for each `{skill:x}` / `{tool:x}` / ... reference in a step."""
    return [(_KIND_OF[k], n) for k, n in _REF.findall(step)]


def check_protocol(p: Protocol) -> list:
    """Return a list of problems. An empty list means the protocol is complete.

    "Complete" follows SPEC.md section 4 (and section 8 for format 2). It says
    nothing about whether the protocol is enforced or followed; read
    `enforced_by` and run the checks for that.
    """
    problems = []
    if p.format not in SUPPORTED_FORMATS:
        problems.append(f"unsupported format {p.format}")
    if not _KEBAB.match(p.name):
        problems.append("name must be kebab-case")
    for label in ("trigger", "exit", "on_failure", "enforced_by", "owner"):
        if not getattr(p, label).strip():
            problems.append(f"{label} is empty")
    if not p.steps:
        problems.append("steps is empty")
    if p.steps and len(p.steps) < 2:
        problems.append("a protocol is ordered steps; one step is a rule or a skill")
    if p.status and p.status not in STATUS_VALUES:
        problems.append(f"unknown status {p.status!r}")
    if p.format >= 2:
        problems += _check_v2(p)
    return problems


def _check_v2(p: Protocol) -> list:
    problems = []

    for kind, names in p.includes.items():
        if kind not in INCLUDE_KINDS:
            problems.append(f"unknown include kind {kind!r}")
            continue
        for n in names:
            if not _KEBAB.match(n):
                problems.append(f"include {kind}: {n!r} must be kebab-case")
        if len(set(names)) != len(names):
            problems.append(f"include {kind}: duplicate name")
    if p.name in p.includes.get("protocols", ()):
        problems.append("a protocol cannot include itself")

    if p.phases:
        ids = [i for i, _ in p.phases]
        for i in ids:
            if not _KEBAB.match(i):
                problems.append(f"phase id {i!r} must be kebab-case")
        if len(set(ids)) != len(ids):
            problems.append("duplicate phase id")
        if ids[0] != "intake":
            problems.append("the first phase must be 'intake'")
        order = {i: n for n, i in enumerate(ids)}
        last = -1
        seen = set()
        for s in p.steps:
            tag = step_phase(s)
            if tag is None:
                problems.append("untagged step: with phases declared, every step needs a [phase] tag")
                continue
            if tag not in order:
                problems.append(f"step tagged with unknown phase {tag!r}")
                continue
            if order[tag] < last:
                problems.append(f"step for phase {tag!r} comes after a later phase")
            last = max(last, order[tag])
            seen.add(tag)
        if "intake" not in seen:
            problems.append("intake phase has no step")
    else:
        for s in p.steps:
            if step_phase(s) is not None:
                problems.append("step has a [phase] tag but no phases are declared")
                break

    for s in p.steps:
        for kind, name in step_references(s):
            if name not in p.includes.get(kind, ()):
                problems.append(f"step references {kind[:-1]}:{name} which is not in includes")

    if p.routing:
        if not p.routing.get("match"):
            problems.append("routing needs at least one match phrase")
        both = set(p.routing.get("match", ())) & set(p.routing.get("exclude", ()))
        if both:
            problems.append("routing: a phrase is in both match and exclude")

    labels = [a for a, _ in p.checks]
    if len(set(labels)) != len(labels):
        problems.append("checks: duplicate label")
    return problems
