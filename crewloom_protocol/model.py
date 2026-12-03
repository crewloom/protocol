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

# Optional fields defined by this format (see SPEC.md).
OPTIONAL_FIELDS = ("format", "status", "check")

SUPPORTED_FORMATS = (1,)

# The status words Crewloom's Brain/ARTIFACT_INDEX.md uses.
STATUS_VALUES = ("planned", "written-not-wired", "written-advisory", "active")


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
        return d
