```
format:      2
name:        research-example
trigger:     a research request arrives
includes:
  skills:    reading
  tools:     web-search
  protocols: sources-check
routing:
  match:     research, literature review
  priority:  2
phases:
  1. intake: Understand the request.
  2. gather: Find sources.
steps:
  1. [intake] Restate the question and scope.
  2. [gather] Use {tool:web-search} and {skill:reading}.
  3. [gather] Run {protocol:sources-check}.
exit:        every claim has a source
checks:
  sources: python3 -c "print('ok')"
on_failure:  stop and report the missing source
enforced_by: advisory
owner:       this file
```
