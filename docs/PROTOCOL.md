# What a Protocol is

Source: Crewloom `Brain/ARTIFACT_TAXONOMY.md` (draft v0.1) and `Brain/ARTIFACT_INDEX.md`, in https://github.com/crewloom/crewloom. This page restates them. Where this page and those files differ, those files win.

## Definition

A Protocol is an ordered set of steps with a trigger and a verifiable exit condition. It is stateful and mandatory: "when X happens, do exactly this."

## Protocol compared with the other artifact types

Crewloom's taxonomy gives every artifact that shapes model behaviour exactly one type. Nine types are listed: Constitution, Rule, Contract, Protocol, Skill, Role, Memory, Guard/Hook, Eval. The three tests that touch Protocol:

| Question | Answer |
|---|---|
| Protocol or Rule? | A Rule holds at any instant and has no order. If there is order, a trigger and an exit condition, it is a Protocol. |
| Protocol or Skill? | A Skill is optional knowledge: "when doing X, this is a good way." A Protocol is mandatory: "when X happens, do exactly this." |
| Workflow? | Not a type. Mandatory means Protocol, optional means Skill. |

The taxonomy table lists a Protocol as advisory with deterministic checkpoints, loaded on trigger. Tools and plugins are not types in that table; this repo does not define them.

## The template

A Protocol is complete only with trigger, ordered steps, exit condition, failure handling and an owner file. The template in the taxonomy has seven fields:

```
name:        <kebab-case>
trigger:     <the event that starts it>
steps:       <ordered, each verifiable>
exit:        <condition checkable by command or schema>
on_failure:  <what to do, who to tell>
enforced_by: <Guard / Hook / CI that checks it, or "advisory">
owner:       <the one file that holds it>
```

This library parses and checks exactly this block (see `examples/sample-protocol.md`).

## Status words

Crewloom marks each protocol honestly. Words used in its index and protocol files:

- **active**: exists and is used.
- **written, advisory**: the text exists; nothing but the model's compliance backs it.
- **written, not wired**: the logic exists in code but no run path calls it yet (for example `model-escalation`).
- **planned**: decided, not built.

A protocol is not called "enforced" until the check that enforces it exists and has been run.

## Protocols that exist in Crewloom today

From `Brain/ARTIFACT_INDEX.md`, as read on 2026-12-03: release, post-push-ci-verification, model-escalation, execution-pipeline, skill-vetting, open-source-vetting, contradiction-adjudication, strategic-decision, sovereign-patent-invention. Their status and enforcement differ; read the index for each one's current state rather than this list.

## Known differences in Crewloom's own documents

- The taxonomy template has seven fields. Crewloom's public blog post on the "Protocol Standard (CPS-1)" names five required parts (trigger, ordered pipeline, deterministic exit condition, failure remediation, owner file). The five are the same ideas as the seven minus `name` and `enforced_by`. The post also says CPS-1 is defined in a TypeScript file in a private repository, which this repo does not read. How CPS-1 and the taxonomy template relate is not stated in either public source.
- The blog post's table gives the example "Feature Engineering Protocol (FEP)". It does not appear in `ARTIFACT_INDEX.md`.
