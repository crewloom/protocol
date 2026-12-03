"""Read and check Crewloom Protocol files. No dependencies."""

from .model import (
    Protocol,
    REQUIRED_FIELDS,
    OPTIONAL_FIELDS,
    V2_FIELDS,
    INCLUDE_KINDS,
    STATUS_VALUES,
    SUPPORTED_FORMATS,
)
from .parser import parse_protocol, ProtocolParseError
from .check import check_protocol
from .compose import validate_composition, route, select_protocol
from .verify import run_check, run_checks, CheckResult

__version__ = "0.3.0"

__all__ = [
    "Protocol",
    "REQUIRED_FIELDS",
    "OPTIONAL_FIELDS",
    "V2_FIELDS",
    "INCLUDE_KINDS",
    "STATUS_VALUES",
    "SUPPORTED_FORMATS",
    "parse_protocol",
    "ProtocolParseError",
    "check_protocol",
    "run_check",
    "run_checks",
    "validate_composition",
    "route",
    "select_protocol",
    "CheckResult",
    "__version__",
]
