# Minimal protocol

```
name:        run-tests-before-merge
trigger:     a pull request is marked ready for review
steps:
  1. Run the project's test command from a clean checkout.
  2. Paste the command and its exit code into the pull request.
exit:        the test command exits 0 and the pull request shows it
on_failure:  stop; report the failing test names; do not mark the pull request ready
enforced_by: advisory
owner:       this file
```
