import re

from .model import Protocol, REQUIRED_FIELDS, OPTIONAL_FIELDS


class ProtocolParseError(ValueError):
    pass


_FENCE = re.compile(r"```[^\n]*\n(.*?)```", re.S)
_KEY = re.compile(r"^([a-z_]+):\s*(.*)$")
_STEP = re.compile(r"^\s*\d+\.\s+(.*)$")


def _find_block(text: str) -> str:
    """Return the first fenced block that opens with a `key:` line and has a `name:` line."""
    for match in _FENCE.finditer(text):
        body = match.group(1)
        lines = [ln for ln in body.splitlines() if ln.strip()]
        if lines and _KEY.match(lines[0]) and any(ln.startswith("name:") for ln in lines):
            return body
    raise ProtocolParseError("no fenced block with a 'name:' field found")


def parse_protocol(text: str) -> Protocol:
    """Parse the fenced `name: ... owner:` block of a Protocol markdown file."""
    block = _find_block(text)
    values: dict = {}
    key = None
    for line in block.splitlines():
        if not line.strip():
            continue
        m = _KEY.match(line)
        if m and not line.startswith(" "):
            key = m.group(1)
            if key in values:
                raise ProtocolParseError(f"duplicate field: {key}")
            values[key] = [m.group(2)] if m.group(2) else []
        elif key is not None:
            values[key].append(line.strip())
        else:
            raise ProtocolParseError(f"text before first field: {line!r}")

    missing = [f for f in REQUIRED_FIELDS if f not in values]
    if missing:
        raise ProtocolParseError("missing field(s): " + ", ".join(missing))

    steps = []
    for raw in values["steps"]:
        m = _STEP.match(raw)
        if m:
            steps.append(m.group(1))
        elif steps:
            steps[-1] += " " + raw  # continuation of the previous step
        else:
            raise ProtocolParseError("steps must be a numbered list")

    def one(k):
        return " ".join(values[k]).strip()

    fmt = 1
    if "format" in values:
        raw = one("format")
        if not raw.isdigit():
            raise ProtocolParseError(f"format must be an integer, got {raw!r}")
        fmt = int(raw)

    known = REQUIRED_FIELDS + OPTIONAL_FIELDS
    extra = {k: one(k) for k in values if k not in known}
    return Protocol(
        name=one("name"),
        trigger=one("trigger"),
        steps=tuple(steps),
        exit=one("exit"),
        on_failure=one("on_failure"),
        enforced_by=one("enforced_by"),
        owner=one("owner"),
        format=fmt,
        status=one("status") if "status" in values else "",
        check=one("check") if "check" in values else "",
        extra=extra,
    )
