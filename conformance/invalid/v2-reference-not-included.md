```
format:      2
name:        bad-reference
trigger:     t
includes:
  tools:     web-search
steps:
  1. Use {tool:web-search}.
  2. Then use {skill:unlisted-skill}.
exit:        e
on_failure:  f
enforced_by: advisory
owner:       this file
```
