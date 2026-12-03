# Philosophy

Short, and limited to what Crewloom's own documents say. No performance or quality claims are made here.

## 1. Prompt text is a request, not a guarantee

Crewloom's taxonomy states this as its first governing principle: any Rule or Protocol that matters should be backed by a Guard, hook, schema or CI check. A model can ignore a paragraph; a failing check cannot be ignored the same way.

What this implies for a Protocol: write the exit condition so a command can check it, and name what checks it in `enforced_by`. If nothing does, write `advisory`.

## 2. Separate things that behave differently

A rule that must hold at every instant, a procedure with an order, optional know-how, and an identity with permissions are different kinds of thing. Keeping them in separate types lets each have its own loading and checking: Rules load always and stay small, Skills load on demand, Protocols load on a trigger.

## 3. One home per fact

Each protocol has one owner file. Everything else links to it. This is a stated principle in the taxonomy and the reason `owner` is a required field.

## 4. Say what is and is not wired

A protocol can be written without being enforced. Crewloom's index records this in plain words (`written, advisory`, `written, not wired`, `planned`). This library keeps that habit: `check_protocol` checks form only, and the README says so.

## What this does not claim

- That Protocols make an agent more accurate. Crewloom's index lists its execution-pipeline protocol as "not measured".
- That the taxonomy is final. It is marked draft v0.1.
- That a protocol in this format is followed. Only a Guard, hook or CI check can show that.
