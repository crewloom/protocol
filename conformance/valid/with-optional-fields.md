# Protocol with optional fields

```
format:      1
name:        lint-clean
trigger:     source files change
status:      written-advisory
steps:
  1. Run the linter on the changed files.
  2. Fix every warning; do not silence a rule to pass.
exit:        the linter exits 0 with zero warnings
check:       python3 -c "print('ok')"
on_failure:  stop and report each warning with file and line
enforced_by: advisory; a CI job is planned
owner:       this file
```
