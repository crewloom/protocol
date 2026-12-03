Prose before the block is ignored.

```
name:        two-step
trigger:     something happens
steps:
  1. First step that is long enough to wrap
     onto a second line.
  2. Second step.
exit:        a command exits 0
on_failure:  stop and report
enforced_by: advisory
owner:       this file
```
