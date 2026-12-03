```
format:      2
name:        other-topic
trigger:     the user asks to fix a bug
routing:
  match:     fix a bug, debug
  exclude:   research
  priority:  1
steps:
  1. Reproduce the bug.
  2. Fix it and re-run the reproduction.
exit:        the reproduction passes
on_failure:  report what was tried
enforced_by: advisory
owner:       this file
```
