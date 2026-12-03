# The idea in one page

## One line

**A protocol is a fixed way of proceeding: it starts when a request arrives, follows set steps in a set order, and is done only when a check says so.**

Think of a meeting protocol: how to dress, how to sit, how to behave, in what order. Nobody improvises it. The same applies to work: a scientific-research protocol first understands the idea, then follows research patterns like a specialized person or a team that splits the tasks, then executes.

## Why

Skills tell a model how to do something well, and the model decides whether to use them. Tools and plugins give it abilities. Nothing in those says what order the work goes in, or when it is finished. So the same request can be handled differently each time, and "done" is a feeling.

A protocol is the missing piece: it organizes the work itself. Skills, tools and plugins are what the work uses. The protocol is how the work proceeds.

## Four parts

1. **Trigger.** What starts it. A request about scientific research starts the scientific research protocol.
2. **Steps.** What happens, in order. The first step is always to understand what the person wants. Only then does the rest begin.
3. **Exit.** How anyone can tell it is done, ideally something a command can check.
4. **Failure.** What to do when it cannot be done, and who to tell.

Two more fields say who holds the protocol and whether anything enforces it (`owner`, `enforced_by`). That is the whole core: seven fields, in `docs/PROTOCOL.md`.

## Bigger work is the same idea, nested

A big protocol is a protocol whose steps use skills, tools, and other protocols. A research protocol can run a "check the sources" protocol as one of its steps, the way a large team hands a piece of work to a specialist group. Nothing new is needed for the idea; format 2 only gives names to what is already there:

- `includes`: what the protocol uses.
- `phases`: named groups of steps, starting with intake.
- `routing`: which requests start it.
- `checks`: more than one exit check.

## The simplest protocol

See `examples/simplest.md`. Eight lines, format 1, no optional fields.

## Two examples

- `examples/build-a-crm.md` (format 2): someone asks for "a CRM". Phases: intake, discover (optional: search existing open-source work the same way each time), vet (optional: check it against written architecture criteria), build (extend the best fit, or build from scratch with a clean architecture if nothing fits), verify. The result is better than the request, not only better ordered, because the way of working is fixed. Discover and vet are choices this protocol makes, not part of every protocol; a protocol can simply run its steps. Generic illustration with placeholder names, not a real Crewloom protocol.
- `examples/scientific-research.md` (format 2): intake, then fixed research phases, using the skills and tools it lists.

## What is core and what could go

Core (the idea does not exist without them): trigger, steps, exit, on_failure.
Bookkeeping, keep but tiny: name, owner, enforced_by.

Format 2 fields, with a suggestion for each (a proposal, not a decision):

| Field | Suggestion | Why |
|---|---|---|
| `phases` with required intake | Keep, but make it one rule: "step 1 is intake", and drop the phase tags on steps | Intake is the heart of the idea; tagging every step is the heavy part |
| `includes` | Make optional, and derive it from `{kind:name}` references in the steps | Stops the same name being written twice |
| `routing` | Make optional, and fold into `trigger` (a trigger is already "when does this start") | Two fields for one thing |
| `checks` | Drop; allow `exit` to hold several lines | `exit` already is the check |
| `{kind:name}` references | Keep, they are the composition | Without them a protocol cannot use anything |
| `priority`, `exclude` | Drop for now | Only matter once many protocols compete |
| `plugins` kind | Drop or rename until Crewloom defines it | Not in the taxonomy |

With those changes format 2 would add one rule (step 1 is intake) and one syntax (`{kind:name}`), and everything else stays as format 1. This is a design proposal; the library and schema in the PR still implement the larger draft.
