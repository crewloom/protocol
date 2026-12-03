```
format:      2
name:        sources-check
trigger:     a draft needs its sources verified
routing:
  match:     check sources, verify citations
  priority:  1
steps:
  1. List every claim in the draft.
  2. Map each claim to a source.
exit:        every claim maps to a source
on_failure:  report the unmapped claims
enforced_by: advisory
owner:       this file
```
