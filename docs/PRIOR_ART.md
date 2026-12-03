# Prior art

Result of a short search on 2026-12-03 (four web searches, a handful of pages read). It is not a systematic survey. Absence of a match here is not proof that nobody has done this.

## Question

Does anyone else define a "protocol" artifact type for AI agents, separate from skills, with a trigger, ordered steps, a checkable exit condition, a failure rule and an owner?

## What was found

| Source | What it defines | How it differs |
|---|---|---|
| Agent Skills specification, https://agentskills.io/specification (read) | A skill is a folder with `SKILL.md`. Required frontmatter: `name`, `description`. Optional: `license`, `compatibility`, `metadata`, `allowed-tools`. | No required trigger, ordered steps, exit condition, failure rule or owner. A skill is on-demand knowledge, which matches Crewloom's "Skill" type, not "Protocol". |
| Agent SOP format, https://github.com/strands-agents/agent-sop/blob/main/rules/agent-sop-format.md (read) | Markdown `.sop.md` files with Overview, Parameters, Steps; RFC 2119 keywords in per-step constraints; optional examples. | Closest match found: ordered steps and requirement levels. The format has no exit condition, failure rule, enforcement or owner field. It is not a typed artifact set alongside skills and rules. |
| AGENTS.md, https://agents.md/ (search result only) | A free-form README for coding agents; described as having no required sections. | Instructions, not a stateful procedure. |
| arXiv 2603.01460, http://arxiv.org/abs/2603.01460 (search snippet only) | A coding system whose planning is "a finite-step protocol". | One system's internal design, not a reusable artifact format. |
| arXiv 2604.04820 (ANX), https://arxiv.org/abs/2604.04820 (search snippet only) | A "protocol-first" design with SOPs whose steps list predecessor steps. | Workflow graph for agent-to-interface interaction; different scope. |

"Protocol" is also used for wire protocols between agents and tools (for example A2A, https://a2aprotocol.ai/blog/a2a-protocol-specification-python, search result only). That is a different meaning: message formats, not procedures an agent must follow.

## Honest reading

In the sources above, none defines a typed "Protocol" artifact with Crewloom's combination of trigger, ordered steps, checkable exit, failure rule, enforcement statement and single owner file, kept distinct from skills and rules. The nearest is Agent SOP. Individual pieces are not new: ordered steps, RFC 2119 requirement levels and "check it with code" are all in use elsewhere. The claim this repository can support is narrower: a small, explicit format that puts those pieces together and requires saying how a procedure is enforced.

Not checked: other languages, closed-source tools, papers beyond the snippets above, and prior use of the word "protocol" for agent procedures in blogs or repos that the four searches did not surface.
