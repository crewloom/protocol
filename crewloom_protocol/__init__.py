"""Read and check Crewloom Protocol files. No dependencies."""

from .model import (
    Protocol,
    REQUIRED_FIELDS,
    OPTIONAL_FIELDS,
    STATUS_VALUES,
    SUPPORTED_FORMATS,
)
from .parser import parse_protocol, ProtocolParseError
from .check import check_protocol
from .verify import run_check, CheckResult

__version__ = "0.2.0"

__all__ = [
    "Protocol",
    "REQUIRED_FIELDS",
    "OPTIONAL_FIELDS",
    "STATUS_VALUES",
    "SUPPORTED_FORMATS",
    "parse_protocol",
    "ProtocolParseError",
    "check_protocol",
    "run_check",
    "CheckResult",
    "__version__",
]
