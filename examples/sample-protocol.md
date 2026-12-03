# Protocol: readme-check (SAMPLE)

This is a teaching sample. It is not one of Crewloom's registered protocols and
nothing in Crewloom runs it. It shows the shape; copy it to start a real one.

```
name:        readme-check
trigger:     a pull request changes README.md
steps:
  1. Run the repository's markdown link check on README.md.
  2. Confirm every command quoted in README.md exits 0 when run from a clean checkout.
  3. Record the commands run and their exit codes in the pull request description.
exit:        both checks exit 0 and the pull request description lists the commands and their exit codes
on_failure:  stop, report the failing link or command and its output; do not mark the pull request ready
enforced_by: advisory (no Guard exists for this sample)
owner:       this file
```

## Limits

- `enforced_by` says advisory, so a model or a person can skip it. A real
  protocol that matters should name the CI job or hook that checks the exit
  condition.
