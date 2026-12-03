# Changelog

Format version and library version are separate. No release has been tagged or published.

## 0.2.0 (unreleased)

Format 1 (draft), first written spec.

- Added `SPEC.md`: definition, fields, completeness, enforcement, versioning, relation to CPS-1.
- Seven-field form stated as the core; CPS-1 documented as an extended profile.
- Added optional fields `format`, `status`, `check`.
- Added `schema/protocol.schema.json` and `Protocol.to_dict()`.
- Added `conformance/` fixtures and tests that check the library and the schema against them.
- Added `run_check` (runs a protocol's `check` command only when called; no shell).
- `check_protocol` now also rejects unsupported formats and unknown statuses.
- Added `docs/PRIOR_ART.md`.

## 0.1.0 (unreleased)

Parser and completeness check for the seven-field template; sample protocol; docs.
