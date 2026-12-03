from dataclasses import dataclass, field

# The seven fields of the template in Brain/ARTIFACT_TAXONOMY.md.
REQUIRED_FIELDS = (
    "name",
    "trigger",
    "steps",
    "exit",
    "on_failure",
    "enforced_by",
    "owner",
)


@dataclass(frozen=True)
class Protocol:
    name: str
    trigger: str
    steps: tuple
    exit: str
    on_failure: str
    enforced_by: str
    owner: str
    extra: dict = field(default_factory=dict)

    @property
    def is_advisory(self) -> bool:
        """True when nothing but the model's own compliance backs this protocol."""
        return self.enforced_by.strip().lower().startswith("advisory")
