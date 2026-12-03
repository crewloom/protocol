# Protocol: scientific-research (SAMPLE, format 2 draft)

A teaching sample for the format 2 draft. It is not a registered Crewloom
protocol, and the skills, tools and the other protocol it names are
illustrative: nothing here says they exist in Crewloom.

```
format:      2
name:        scientific-research
status:      planned
trigger:     the user asks for a scientific literature search, a review of evidence, or a research summary
includes:
  skills:    literature-review, statistics-check
  tools:     web-search, pdf-reader
  protocols: citation-check
routing:
  match:     scientific research, literature review, review the evidence, research summary
  exclude:   write code
  priority:  5
phases:
  1. intake: Understand what the user wants before any searching.
  2. gather: Find sources.
  3. analyze: Read and compare them.
  4. deliver: Write the answer with its sources.
steps:
  1. [intake] Restate the question, the scope, the time range and the output the user wants. Ask only about gaps that would change the search.
  2. [intake] Record the confirmed question; do not search until it is recorded.
  3. [gather] Search with {tool:web-search}; read papers with {tool:pdf-reader}. Keep a list of every source opened.
  4. [analyze] Apply {skill:literature-review} to group and compare the sources.
  5. [analyze] Apply {skill:statistics-check} to every quantitative claim you plan to repeat.
  6. [deliver] Run {protocol:citation-check} on the draft.
  7. [deliver] Write the answer: findings, confidence, and what could not be confirmed.
exit:        every claim in the answer maps to a listed source, and the citation check exits 0
checks:
  citations: python3 scripts/citation_check.py draft.md
on_failure:  stop at the failing step; report which step failed and what is missing; never present unsourced claims as findings
enforced_by: advisory (no Guard exists for this sample)
owner:       this file
```

## Limits

- `routing` only helps pick this protocol. A router that understands intent can sit on top.
- `includes` declares what the protocol may use. It does not install or check that those exist; `validate_composition` can check names against lists you pass in.
