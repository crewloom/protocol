import re

from .model import Protocol, REQUIRED_FIELDS, OPTIONAL_FIELDS, V2_FIELDS


class ProtocolParseError(ValueError):
    pass


_FENCE = re.compile(r"```[^\n]*\n(.*?)```", re.S)
_KEY = re.compile(r"^([a-z_]+):\s*(.*)$")
_STEP = re.compile(r"^\s*\d+\.\s+(.*)$")
_SUBKEY = re.compile(r"^([a-z][a-z0-9_-]*):\s*(.*)$")
_PHASE = re.compile(r"^\d+\.\s+([a-z][a-z0-9-]*):\s*(.*)$")


def _find_block(text: str) -> str:
    """Return the first fenced block that opens with a `key:` line and has a `name:` line."""
    for match in _FENCE.finditer(text):
        body = match.group(1)
        lines = [ln for ln in body.splitlines() if ln.strip()]
        if lines and _KEY.match(lines[0]) and any(ln.startswith("name:") for ln in lines):
            return body
    raise ProtocolParseError("no fenced block with a 'name:' field found")


def _names(raw: str) -> tuple:
    return tuple(n.strip() for n in raw.split(",") if n.strip())


def _parse_includes(lines):
    out = {}
    for ln in lines:
        m = _SUBKEY.match(ln)
        if not m:
            raise ProtocolParseError(f"includes: expected 'kind: name, name', got {ln!r}")
        if m.group(1) in out:
            raise ProtocolParseError(f"includes: duplicate kind {m.group(1)}")
        out[m.group(1)] = _names(m.group(2))
    return out


def _parse_phases(lines):
    phases = []
    for ln in lines:
        m = _PHASE.match(ln)
        if m:
            phases.append([m.group(1), m.group(2)])
        elif phases and not re.match(r"^\d+\.", ln):
            phases[-1][1] = (phases[-1][1] + " " + ln).strip()
        else:
            raise ProtocolParseError(f"phases: expected '1. id: description', got {ln!r}")
    return tuple((i, t) for i, t in phases)


def _parse_routing(lines):
    out = {}
    for ln in lines:
        m = _SUBKEY.match(ln)
        if not m:
            raise ProtocolParseError(f"routing: expected 'key: value', got {ln!r}")
        key, val = m.group(1), m.group(2)
        if key in ("match", "exclude"):
            out[key] = _names(val)
        elif key == "priority":
            if not val.strip().isdigit():
                raise ProtocolParseError(f"routing: priority must be a non-negative integer, got {val!r}")
            out["priority"] = int(val)
        else:
            raise ProtocolParseError(f"routing: unknown key {key!r}")
    return out


def _parse_checks(lines):
    out = []
    for ln in lines:
        m = _SUBKEY.match(ln)
        if not m or not m.group(2).strip():
            raise ProtocolParseError(f"checks: expected 'label: command', got {ln!r}")
        out.append((m.group(1), m.group(2).strip()))
    return tuple(out)


def parse_protocol(text: str) -> Protocol:
    """Parse the fenced `name: ... owner:` block of a Protocol markdown file.

    Format 2 fields (includes, phases, routing, checks) are interpreted only
    when the file says `format: 2`; in a format 1 file they are kept as plain
    extra fields, so format 1 files mean the same thing they always did.
    """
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

    v2 = {}
    if fmt >= 2:
        if "includes" in values:
            v2["includes"] = _parse_includes(values["includes"])
        if "phases" in values:
            v2["phases"] = _parse_phases(values["phases"])
        if "routing" in values:
            v2["routing"] = _parse_routing(values["routing"])
        if "checks" in values:
            v2["checks"] = _parse_checks(values["checks"])
        known = REQUIRED_FIELDS + OPTIONAL_FIELDS + V2_FIELDS
    else:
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
        **v2,
    )
