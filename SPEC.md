# Crewloom Protocol Format, version 1 (draft) and version 2 (proposed draft)

Status: draft. Section 8 proposes format 2 and is not yet reviewed or released. Version 1 describes what Crewloom's own documents define today, tightened where they were silent. The keywords MUST, SHOULD and MAY are used as in RFC 2119.

Sources: `Brain/ARTIFACT_TAXONOMY.md` (draft v0.1) and `Brain/ARTIFACT_INDEX.md` in https://github.com/crewloom/crewloom. If they change, this spec is updated; where they differ, this spec says so in section 7.

## 1. What a Protocol is

A Protocol is a written procedure for an AI agent with a trigger, ordered steps, an exit condition, a failure rule and one owner file. It is *declared* mandatory: "when X happens, do exactly this." This format does not make a protocol mandatory in fact. Only a check outside the model can do that (section 5), and `enforced_by` states honestly what that check is.

A Skill is optional know-how. A Rule holds at every instant and has no order. If a document has order, a trigger and an exit condition, it is a Protocol.

## 2. File form

A Protocol file is Markdown. The protocol is the first fenced code block whose first non-blank line is a `key:` line and which contains a `name:` line. Text outside that block is documentation and is ignored by parsers.

Inside the block, each field is `key: value` at column 0. `steps` is followed by a numbered list (`1.`, `2.`, ...) on indented lines; a line that is not numbered continues the previous step. Any other field's value may continue on indented lines.

## 3. Fields

Core fields (all MUST be present and non-empty):

| Field | Meaning |
|---|---|
| `name` | kebab-case identifier |
| `trigger` | the event that starts the protocol |
| `steps` | numbered, ordered, each verifiable; MUST have at least two (one step is a Rule or a Skill) |
| `exit` | the condition that ends the protocol, checkable by a command or a schema |
| `on_failure` | what to do and who to tell when a step or the exit fails |
| `enforced_by` | the Guard, hook or CI check that enforces it, or `advisory` |
| `owner` | the one file that holds the protocol; everything else links to it |

Optional fields:

| Field | Meaning |
|---|---|
| `format` | integer format version. Absent means `1`. A parser MUST reject a version it does not support. |
| `status` | one of `planned`, `written-not-wired`, `written-advisory`, `active` (the words in `ARTIFACT_INDEX.md`) |
| `check` | one command that tests the exit condition; exit code 0 means it holds (section 5) |

Unknown fields MUST be kept, not dropped, and MUST NOT change whether the protocol is complete.

## 4. Complete

A protocol is **complete** when: the format is supported; all seven core fields are present and non-empty; `name` is kebab-case; there are at least two steps; `status`, if present, is one of the four values. Completeness is about form only.

`active` means the protocol is in use. It does not mean enforced: Crewloom's index lists active protocols that are partly or fully advisory, and the `enforced_by` field is where that is stated.

## 5. Enforcement and `check`

- `enforced_by: advisory` means nothing but the agent's compliance backs the protocol.
- A protocol SHOULD NOT be described as enforced until its enforcing check exists and has been run.
- `check`, when present, is a single command line. `verify` support (`run_check` in this library) splits it into arguments and runs it without a shell. Running it executes code with the caller's privileges, so a tool MUST NOT run `check` unless the caller asks for it, and SHOULD only run checks from protocol files it trusts.
- `check` tests the exit condition. It does not prove each step was followed.

## 6. Versioning

The format version is an integer. A file says which version it uses with `format:`; absent means 1. Format 2 is a strict superset of format 1: every complete format 1 file means the same thing under a format 2 parser. A format 1 parser rejects `format: 2` files (rule in section 3), which is how old tools fail loudly instead of ignoring new fields. A change that makes a previously complete protocol incomplete, or changes a field's meaning, raises it. See `CHANGELOG.md`. The conformance suite in `conformance/` states which files a version-1 parser accepts and rejects; `schema/protocol.schema.json` describes the JSON form (`Protocol.to_dict()`).

## 7. Relation to CPS-1 (extended profile)

Crewloom's public blog post "The Model Proposes, Deterministic Code Decides" (https://crewloom.org/blog/the-model-proposes-deterministic-code-decides/) describes the "Crewloom Protocol Standard (CPS-1)" with five required parts. For this repository, **the seven-field form is the core**, and **CPS-1 is an extended profile of it**: a stricter, typed representation used inside the Crewloom agent project, which defines additional structured fields that this repository does not specify.

Mapping of the five public CPS-1 parts to the core:

| CPS-1 part | Core field |
|---|---|
| Trigger | `trigger` |
| Ordered Pipeline | `steps` |
| Deterministic Exit Condition | `exit` |
| Failure Remediation | `on_failure` |
| Sovereign Owner | `owner` |

`name` and `enforced_by` exist only in the core. A CPS-1 protocol that has the five parts plus a name and an `enforced_by` statement is a valid core protocol. This mapping is by meaning of the public descriptions; it has not been checked against the CPS-1 implementation.

## 8. Format 2 (proposed draft): composition, phases, routing, checks

Format 2 is for protocols that are bigger than a list of steps: a protocol that bundles skills, tools, plugins and other protocols, works in named phases starting with intake, says which requests it handles, and has more than one exit check. A file opts in with `format: 2`. Under `format: 1` the four fields below are not interpreted; they are kept as plain extra fields (section 3), so format 1 files keep their meaning.

All seven core fields stay required and mean the same thing.

### 8.1 `includes`: what the protocol is built from

```
includes:
  skills:    literature-review, statistics-check
  tools:     web-search
  plugins:   some-plugin
  protocols: citation-check
```

Kinds are `skills`, `tools`, `plugins`, `protocols`. Names are kebab-case. `includes` declares what the protocol may use; it does not install anything or prove the names exist. A steps line MAY refer to an included item as `{skill:name}`, `{tool:name}`, `{plugin:name}` or `{protocol:name}`; a reference to something not listed in `includes` makes the protocol incomplete. A protocol MUST NOT include itself, and a set of protocols MUST NOT include each other in a cycle. `validate_composition` checks both, and checks names against lists of known skills, tools and plugins when the caller passes them. A protocol included by another runs to its own exit condition as part of the step that references it.

### 8.2 `phases`: a fixed way of proceeding

```
phases:
  1. intake: Understand what the user wants before any searching.
  2. gather: Find sources.
```

When `phases` is declared: the first phase MUST be `intake`; every step MUST start with a `[phase-id]` tag naming a declared phase; steps MUST appear in phase order; the `intake` phase MUST have at least one step. This is what stops improvised work: nothing in a later phase can come before the intake step in the file. Without `phases`, `[tag]` prefixes are an error.

### 8.3 `routing`: how a request selects a protocol

```
routing:
  match:     scientific research, literature review
  exclude:   write code
  priority:  5
```

`match` (at least one phrase) lists phrases that make the protocol a candidate; `exclude` lists phrases that rule it out; `priority` (default 0) breaks ties. The reference router (`route`, `select_protocol`) does case-insensitive substring matching, ranks by priority then number of matched phrases, and returns no choice when the top two tie, so the caller can ask the user. Keyword matching is a floor, not intent understanding. A smarter router, including a model, MAY pick candidates, but the choice among protocols SHOULD still go through the declared `routing` so it can be inspected.

### 8.4 `checks`: more than one exit check

```
checks:
  citations: python3 scripts/citation_check.py draft.md
```

Labeled commands, each tested like `check` (section 5): exit code 0 means it holds, nothing runs unless the caller asks (`run_checks`, which runs `check` then each `checks` entry and stops at the first failure). Labels are unique.

### 8.5 What format 2 does not do

It does not run phases, call tools or choose models; it describes and validates. It does not guarantee a protocol is followed; `enforced_by` and the checks say how it is enforced. The JSON Schema covers form; ordering, tag and reference rules are enforced by `check_protocol`.

### 8.6 Open design questions

See `docs/FORMAT2-QUESTIONS.md`.
