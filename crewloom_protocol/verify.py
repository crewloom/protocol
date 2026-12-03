import shlex
import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class CheckResult:
    ran: bool
    ok: bool
    exit_code: int
    output_tail: str


def _run(command, cwd, timeout):
    try:
        argv = shlex.split(command)
        done = subprocess.run(
            argv, cwd=cwd, capture_output=True, text=True, timeout=timeout
        )
    except (OSError, subprocess.TimeoutExpired, ValueError) as err:
        return CheckResult(True, False, -1, f"{type(err).__name__}: {err}")
    out = (done.stdout + done.stderr)[-500:]
    return CheckResult(True, done.returncode == 0, done.returncode, out)


def run_check(protocol, cwd=None, timeout=60):
    """Run the protocol's `check` command and report whether its exit condition holds.

    This EXECUTES the command written in the protocol file, with the caller's
    privileges. Nothing in this library calls it automatically: parsing and
    `check_protocol` never run commands. Only call it on protocol files you trust.

    The command is split with shlex and run without a shell, so pipes,
    redirects and `&&` are not interpreted. Exit code 0 means the exit
    condition holds. A protocol with no `check` returns ran=False, ok=False.
    """
    if not protocol.check.strip():
        return CheckResult(False, False, -1, "no check declared")
    return _run(protocol.check, cwd, timeout)


def run_checks(protocol, cwd=None, timeout=60):
    """Run `check` (if any) and every format 2 `checks` command, in order.

    Returns a list of (label, CheckResult). Same warning as run_check: this
    executes code from the protocol file. It stops at the first failure.
    """
    commands = []
    if protocol.check.strip():
        commands.append(("check", protocol.check))
    commands += list(protocol.checks)
    results = []
    for label, cmd in commands:
        res = _run(cmd, cwd, timeout)
        results.append((label, res))
        if not res.ok:
            break
    return results
