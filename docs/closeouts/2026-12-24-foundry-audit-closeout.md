# Project audit and doc-seed closeout: AskJamie-FoundRy

Historical record. Audit run 2026-07-24 (inferred from file times) against commit `8638576`. Recorded 2026-12-24.
It does not describe current `main`.

## Verdict

Purpose CLEAR. `AGENTS.md` and `CLAUDE.md` judged present and solid. No files changed.
One scope omission did not justify churn in a deliberately maintained guide.

## Report as delivered (condensed; client name redacted)

**Purpose.** R&D and governance relay for the AskJamie ecosystem. Not a deployed application.
Shapes capability architecture before capabilities graduate into governed child repositories.

**What it did.** Held the child-repo template, the registry of 9 governed child repos, manifest and
registry schemas, governance docs, Python validation utilities, two staged capabilities under
`archive/` (AJ01 and BRG00), and an Agent Skills library under `.agents/skills/`.

| Component | Role |
| --- | --- |
| `_template/` | Scaffold for new child repos |
| `registry/index.yaml`, `triage.md` | Child-repo catalog and intake log |
| `schemas/` | Manifest and registry contracts |
| `docs/` | Governance, naming, migration, ecosystem map, staged workflows |
| `scripts/` | Manifest validator, registry check, legacy scripts |
| `archive/` | Capabilities staged for graduation |
| `.agents/skills/` | Project-local skills |
| `.agents/memory/` | Persistent project memory |

**Flags raised then.** `AGENTS.md` scope omitted `.agents/`. `manifest-audit.py`, `foundry-sync.py`
and `sync-report.py` referenced stale fields or paths (as already noted in `AGENTS.md`).

## Corrections to that report

1. "30 commits deep" was wrong. The log was limited to 30; the commit had 53.
2. "Both validators pass" was repeated from `AGENTS.md`. The audit ran neither.
3. "No contradictions" was overstated. Much of `docs/`, the registry and `replit.md` were not read,
   and `CHANGELOG.md` disagreed with the tree.

## Superseded as of `a4b5002` (2026-12-22)

- `AGENTS.md` now lists `.agents/skills/` and describes the `workbench/` application.
- `archive/` was replaced by `capabilities/`.
- `manifest-audit.py` was removed; the other two scripts no longer cite the old paths.
- `manifest.yaml` declares public visibility; the report's "private" description no longer applies.
- `validate-manifest.py manifest.yaml` and `check-registry.py` passed on 2026-12-24.

No follow-up work is carried by this record.
