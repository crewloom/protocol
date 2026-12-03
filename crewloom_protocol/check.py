import re

from .model import Protocol, STATUS_VALUES, SUPPORTED_FORMATS

_KEBAB = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")


def check_protocol(p: Protocol) -> list:
    """Return a list of problems. An empty list means the protocol is complete.

    "Complete" follows SPEC.md section 4: all seven core fields present and
    non-empty, at least two steps, kebab-case name, a supported format, a known
    status if one is given. It says nothing about whether the protocol is
    enforced or followed; read `enforced_by` and run `check` for that.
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
    return problems
