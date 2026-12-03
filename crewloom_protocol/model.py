from dataclasses import dataclass, field

# Core fields: the seven fields of the template in Crewloom's Brain/ARTIFACT_TAXONOMY.md.
REQUIRED_FIELDS = (
    "name",
    "trigger",
    "steps",
    "exit",
    "on_failure",
    "enforced_by",
    "owner",
)

# Optional fields defined by format 1.
OPTIONAL_FIELDS = ("format", "status", "check")

# Optional fields defined by format 2 (draft). Only interpreted when format >= 2.
V2_FIELDS = ("includes", "phases", "routing", "checks")

SUPPORTED_FORMATS = (1, 2)

# The status words Crewloom's Brain/ARTIFACT_INDEX.md uses.
STATUS_VALUES = ("planned", "written-not-wired", "written-advisory", "active")

# Kinds of thing a format 2 protocol can include.
INCLUDE_KINDS = ("skills", "tools", "plugins", "protocols")


@dataclass(frozen=True)
class Protocol:
    name: str
    trigger: str
    steps: tuple
    exit: str
    on_failure: str
    enforced_by: str
    owner: str
    format: int = 1
    status: str = ""
    check: str = ""
    # format 2 (empty for format 1 protocols):
    includes: dict = field(default_factory=dict)   # kind -> tuple of names
    phases: tuple = ()                             # ((id, description), ...)
    routing: dict = field(default_factory=dict)    # match, exclude: tuples; priority: int
    checks: tuple = ()                             # ((label, command), ...)
    extra: dict = field(default_factory=dict)

    @property
    def is_advisory(self) -> bool:
        """True when nothing but the model's own compliance backs this protocol."""
        return self.enforced_by.strip().lower().startswith("advisory")

    def to_dict(self) -> dict:
        """The JSON form that schema/protocol.schema.json describes."""
        d = {
            "format": self.format,
            "name": self.name,
            "trigger": self.trigger,
            "steps": list(self.steps),
            "exit": self.exit,
            "on_failure": self.on_failure,
            "enforced_by": self.enforced_by,
            "owner": self.owner,
        }
        if self.status:
            d["status"] = self.status
        if self.check:
            d["check"] = self.check
        if self.includes:
            d["includes"] = {k: list(v) for k, v in self.includes.items()}
        if self.phases:
            d["phases"] = [{"id": i, "description": t} for i, t in self.phases]
        if self.routing:
            r = {"match": list(self.routing.get("match", ()))}
            if self.routing.get("exclude"):
                r["exclude"] = list(self.routing["exclude"])
            if "priority" in self.routing:
                r["priority"] = self.routing["priority"]
            d["routing"] = r
        if self.checks:
            d["checks"] = [{"label": a, "command": b} for a, b in self.checks]
        return d
