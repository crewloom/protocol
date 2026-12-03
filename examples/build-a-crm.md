```
format:      2
name:        build-a-crm
trigger:     the user asks for a CRM, or a customer-tracking tool
includes:
  tools:     web-search, code-search
  skills:    architecture-review, test-writing
routing:
  match:     crm, customer tracking, customer relationship
phases:
  1. intake:   Understand what is really needed.
  2. discover: (optional phase, this protocol chooses it) Look for existing open-source work before writing anything.
  3. vet:      (optional phase, this protocol chooses it) Check what was found against written architecture criteria.
  4. build:    Extend the best fit, or build from scratch if nothing fits.
  5. verify:   Prove it works on the intake examples.
steps:
  1. [intake] Ask what the business sells, who the users are, and what they do today. Write the answers back in five lines and get a yes.
  2. [intake] List the jobs a CRM must do beyond what was asked: import contacts, avoid duplicates, record who changed what, export data.
  3. [discover] Search open-source CRMs, libraries and skills with {tool:web-search} and {tool:code-search}, using the same query pattern each time. Keep a list of candidates with licence and last activity.
  4. [vet] Review each candidate's code with {skill:architecture-review} against the written criteria: clear data model, tests, maintained, licence allows use, no hidden coupling. Reject or accept each one in writing.
  5. [build] If a candidate passed, extend it and keep the changes small and separate. If none passed, build from scratch: data model first (contacts, companies, deals, activities), clear layers, tests alongside code.
  6. [build] Add the usual missing pieces: search, permissions, backups, empty and error states.
  7. [verify] Test with the intake examples and with messy data using {skill:test-writing}.
  8. [verify] Hand over with a short guide, the known gaps, and the next three improvements.
exit:        the intake examples run end to end, every rejected or accepted candidate has a written reason, and the known gaps are written down
on_failure:  stop at the failing step, say what failed, ask the user
enforced_by: advisory
owner:       this file
```

Illustrative example, not a real Crewloom protocol; the skill and tool names are placeholders. Only intake is required by format 2; discover and vet are phases this protocol chooses, and many protocols have no discovery at all. The point: the user asked for "a CRM", and the protocol makes the work look for what already exists, check it against fixed criteria, then extend or build properly, so the result is better than the request and not only better ordered. It uses the format 2 fields as they are: phases (with intake first), routing to select it, and `includes` for what it uses.
