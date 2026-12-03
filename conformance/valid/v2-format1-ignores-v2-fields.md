A format 1 file that happens to use format 2 field names. A format 2 parser
keeps them as plain extra fields and does not interpret them.

```
format:      1
name:        old-style
trigger:     t
includes:
  gadgets:   not-checked
steps:
  1. [nowhere] one
  2. two
exit:        e
on_failure:  f
enforced_by: advisory
owner:       this file
```
