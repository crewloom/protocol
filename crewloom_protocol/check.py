import re

from .model import Protocol

_KEBAB = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")


def check_protocol(p: Protocol) -> list:
    """Return a list of problems. An empty list means the protocol is complete.

    "Complete" follows Brain/ARTIFACT_TAXONOMY.md principle 4: trigger, ordered
    steps, exit condition, failure handling, owner file. It says nothing about
    whether the protocol is enforced; read `enforced_by` for that.
    """
    problems = []
    if not _KEBAB.match(p.name):
        problems.append("name must be kebab-case")
    for label in ("trigger", "exit", "on_failure", "enforced_by", "owner"):
        if not getattr(p, label).strip():
            problems.append(f"{label} is empty")
    if not p.steps:
        problems.append("steps is empty")
    if p.steps and len(p.steps) < 2:
        problems.append("a protocol is ordered steps; one step is a rule or a skill")
    return problems
