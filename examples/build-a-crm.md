```
name:        build-a-crm
trigger:     the user asks for a CRM, or a customer-tracking tool
steps:
  1. Intake: ask what the business sells, who the users are, and what they do today (spreadsheets, email). Write the answers back in five lines and get a yes.
  2. List the jobs the CRM must do beyond what was asked: import existing contacts, avoid duplicates, record who changed what, export data.
  3. Design the data model first: contacts, companies, deals, activities. Check it against three real examples from the intake.
  4. Build the smallest version that lets one user finish one real task from start to end.
  5. Add the usual missing pieces: search, permissions, backups, empty and error states.
  6. Test with the intake examples and with messy data (duplicates, blank fields, wrong formats).
  7. Hand over with a short guide, the known gaps, and the next three improvements.
exit:        the intake examples run end to end, and the known gaps are written down
on_failure:  stop at the failing step, say which intake example failed, ask the user
enforced_by: advisory
owner:       this file
```

Illustrative example. It shows the point of a protocol: the user asked for "a CRM", and the steps carry what a careful team would add without being asked.
