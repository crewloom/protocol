# Crewloom Protocol Format, version 1 (draft)

Status: draft. Version 1 describes what Crewloom's own documents define today, tightened where they were silent. The keywords MUST, SHOULD and MAY are used as in RFC 2119.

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

The format version is an integer. Compatible additions (new optional fields) do not change it. A change that makes a previously complete protocol incomplete, or changes a field's meaning, raises it. See `CHANGELOG.md`. The conformance suite in `conformance/` states which files a version-1 parser accepts and rejects; `schema/protocol.schema.json` describes the JSON form (`Protocol.to_dict()`).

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
