```
name:        answer-with-sources
trigger:     the user asks a factual question
steps:
  1. Restate the question in one sentence.
  2. Find at least two sources.
  3. Answer, and cite each source.
exit:        every claim in the answer has a cited source
on_failure:  say what could not be confirmed
enforced_by: advisory
owner:       this file
```
