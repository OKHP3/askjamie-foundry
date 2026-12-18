# Resume Representative

[Original GPT configuration and starters](origin/gpt-config/2026-11-24/config.json) · [Hosted plugin and restored knowledge files](../../docs/migrations/askjamie-gpt-plugin-inventory.md#hosted-release-files)

Public child capability of AskJamie FoundRy.

Turn supplied career evidence into role-specific professional narratives.

The [Résumé Generator](skills/okhp3-resume-generator/SKILL.md) turns one
posting and a candidate's work history into an interview-focused résumé. Start
there for the finished draft, or use [Targeted Resume](skills/okhp3-targeted-resume/SKILL.md)
when the candidate also needs the evidence behind individual claims.

The [LinkedIn DM reconciliation skill](skills/okhp3-linkedin-dm-reconcile/SKILL.md)
reconciles email alerts with incoming and outgoing messages before deciding
which request remains open. It is an exact portable mirror of the Skillz core,
with analytical review only. See [routing and synchronization](docs/linkedin-dm-reconcile.md).

LinkedIn-specific job-search work has three packages that route to the
shared skills rather than repeating them:
[candidate profile](skills/okhp3-linkedin-candidate-profile/SKILL.md) lines up
criteria, profile and master résumés;
[job search](skills/okhp3-linkedin-job-search/SKILL.md) builds searches and
alert specs and turns alerts into verified leads; and
[application route](skills/okhp3-linkedin-application-route/SKILL.md) handles
Easy Apply versus company-site applies. Draftable source with synthetic cases;
see [the release note](docs/linkedin-job-search-skills-2026-12-12.md).

[Preparation filing](skills/okhp3-career-file-routing/references/filing-contract.md)
keeps all new role, application and interview prep in the matching role's
`supporting-details` subfolder. The final tailored résumé stays one level up.

The [interview evidence map](skills/okhp3-interview-evidence-map/SKILL.md)
connects a specific role to defensible stories, public-work evidence and honest
gaps. The [interview questions skill](skills/okhp3-interview-questions/SKILL.md)
preserves candid concerns while removing unsupported premises. Both are
draftable source with analytical review. See the
[extraction and review](../../docs/interview-skills-2026-11-09.md) and
[exact Skillz mirror manifest](../../docs/interview-skills-sync-2026-11-09.json).

Use [application capacity](skills/okhp3-application-capacity/SKILL.md)
when saved applications compete for a limited number of active submissions.
Verify affected [draft selections](skills/okhp3-application-submission-proof/references/submission-record.md)
before any authorized attempt. After confirmation, resolve
[tracker exceptions](skills/okhp3-application-status-reconcile/references/tracker-exceptions.md)
even if the displayed stage already matches.

The [application status reconcile skill](skills/okhp3-application-status-reconcile/SKILL.md) covers staged application evidence, tracker coverage, authorized corrections, and owner closeout. It is a companion workflow with analytical evaluation evidence.

The [interview cue-card skill](skills/okhp3-interview-cue-cards/SKILL.md) turns supplied evidence and prior responses into concise, defensible preparation and practice cues. Its evaluation design is not a live benchmark.

The [application submission proof skill](skills/okhp3-application-submission-proof/SKILL.md)
checks the exact role and final attachment, then verifies the immediate receipt.

The [interview follow-up draft skill](skills/okhp3-interview-follow-up-draft/SKILL.md) covers short notes, next-step inquiries and [detailed thank-yous](skills/okhp3-interview-follow-up-draft/references/detailed-thank-you.md) connecting a takeaway to work the candidate can show and a benefit the team could test. It remains a source-only candidate with native host behavior untested.

The [career workflow skill map](docs/career-workflow-skills.md) explains the
reusable methods, existing package owners and evidence limits.

- [Saved-opportunity triage](skills/okhp3-saved-opportunity-triage/SKILL.md)
- [Indeed Job Board](skills/okhp3-indeed-job-board/SKILL.md): an Indeed adapter
  over the neutral profile, résumé, search, apply and tracking packages.
- [Work Search Evidence](skills/okhp3-work-search-evidence/SKILL.md): actual dated
  activity records, with program counting reviewed separately.
- [Career Artifact Audit](skills/okhp3-career-artifact-audit/SKILL.md): read-only
  file and reference verification across local and cloud storage.

The two new packages are source releases with analytical review and synthetic
cases. Installation, live benchmarks and unseen holdouts remain unverified.

Use Record Location Reconciliation for authorized moves that preserve versions
and for verifying affected paths and tracker links. Skillz is the canonical
source for this companion skill.
[Skillz Forge listing](https://okhp3.github.io/skillz/#/skills/knowledge-operations/okhp3-record-location-reconciliation) ·
[Canonical SKILL.md](https://github.com/OKHP3/skillz/blob/main/knowledge-operations/okhp3-record-location-reconciliation/SKILL.md) ·
[November 10 field observation](https://github.com/OKHP3/skillz/blob/main/knowledge-operations/okhp3-record-location-reconciliation/benchmarks/field-observation-2026-11-10.md)

The complete pinned GitHub snapshot is imported under
[origin/repository/](origin/repository/): 392 files and 2,013,468 bytes,
with original filenames, bytes and provenance. Registry migration status is
`imported`. This records source consolidation only. Portable skill conversion,
configured GPT capture, Replit reconciliation and host acceptance remain open.

- [Concept-first outreach skill candidate](skills/concept-first-outreach/SKILL.md): plan a concept-led approach to a decision maker, with a deliverable set, send order, reply playbook, and cadence. Integration candidate, analytically reviewed 2026-11-09; not host-tested.
- [Preserved Replit environment delta](origin/replit/README.md)
- [Preservation scope and licensing](origin/README.md)
- [Per-file source and SHA-256 index](origin/source-index.json)
- [Conversion dossier](docs/conversion.md)
- [Migration, reconciliation and rollback](../../docs/migrations/aj01-aj02-2026-10-19.md)
- [Later child-source reconciliation](../../docs/migrations/aj01-aj02-source-reconciliation.md)
- Original GitHub source commit `6744330681e0ddc55d6542aaa783cb9944df3092`. Its [pinned snapshot](origin/repository/) remains in FoundRy.
- [Existing website](https://askjamie.bot/lens-system/resume-representative/)
- [Legacy GPT](https://chatgpt.com/g/g-691fb05c86c881919eec171e62fe1e00-resume-representative-by-askjamietm)
- [Coordination issue](https://github.com/OKHP3/askjamie-foundry/issues/58)

Jamie selected this public destination and authorized the source consolidation
on 2026-10-19. Private application state and every permanent-private capability
remain protected. Shared contributor tooling is preserved as historical source,
not a product entry point. New product work belongs in
`skills/resume-representative/SKILL.md` after source and reuse rights are established.

The [résumé quality layer](skills/README.md#résumé-quality-layer) adds a
ledger-driven [quality gate](skills/okhp3-resume-quality-gate/SKILL.md),
[corpus perfection](skills/okhp3-resume-corpus-perfection/SKILL.md) for upgrading
existing résumés without touching originals, and an AI first-read
[screen simulation](skills/okhp3-resume-screen-simulation/SKILL.md). Draftable
source with analytical review.

The [job screening handoff skill](skills/okhp3-job-screening-handoff/SKILL.md)
turns screening notices into a candidate-owned checklist and preserves the last
verified checkpoint. Its public evaluation evidence is analytical.

The [resume evidence reconciliation skill](skills/resume-evidence-reconciliation/SKILL.md)
audits a specific resume against its masters and prior versions. It produces a
source-linked review without rewriting the resume or changing application state.
The source is an integration candidate with analytical review evidence.
For a specific minimum-years or coupled experience requirement, use the
[qualifying-experience audit](skills/okhp3-qualifying-experience-audit/SKILL.md).

The [role-to-practice skill](skills/okhp3-role-to-practice/SKILL.md) maps a
specific opening and supplied career evidence to qualification gaps, learning,
and a synthetic practice exercise. Its [release review](skills/okhp3-role-to-practice/evals/review.md)
records the evaluation limits.

## Career reference and coaching companions

- [Lifetime Career Reference](skills/okhp3-lifetime-career-reference/SKILL.md)
  compiles a private biography, registers and bibliography from the existing
  career canon. Source intake and claim resolution retain their upstream owners.
- [Role Master Resumes](skills/okhp3-role-master-resumes/SKILL.md) creates stable,
  source-linked role-family baselines and requested format editions.
- [Coaching Engagement](skills/okhp3-coaching-engagement/SKILL.md) maintains a
  private intake/meeting record, service-term questions and evidence-backed
  follow-ups while preserving the existing application owner.

These 0.2.0 packages are draftable source candidates with synthetic development
cases and analytical review. See [extraction and review](docs/career-library-skills-2026-11-09.md).
Matched model benchmarks, unseen holdouts and native-host acceptance are not established.
