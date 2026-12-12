# LinkedIn job-search skills

Prepared 2026-12-12 from the owner's request to turn what supervised LinkedIn
job-search work had taught into reusable, platform-specific skills. Private
criteria, employers, applications, contacts, pay and storage locators are
excluded. Every example is synthetic.

## Why three packages

The shared career skills are deliberately platform-neutral. LinkedIn adds its
own rules that those packages should not carry: refused hosted browsers, job
IDs and reposts, alert emails as the cheapest feed, two apply routes, a
review screen with defaults, and an Applied label that means different things
on each route. Profile editing mechanics already live in Skillz
`social-posting/okhp3-linkedin-browser-ops`, and DM context in
`okhp3-linkedin-dm-reconcile`, so these packages route to them instead of
copying them.

| Package | Stage | Fills | Composes with |
|---|---|---|---|
| [LinkedIn candidate profile](../skills/okhp3-linkedin-candidate-profile/SKILL.md) | Materials | Criteria, profile and master-résumé alignment; Open to Work mapping | Career profile alignment, role master résumés, LinkedIn browser ops |
| [LinkedIn job search](../skills/okhp3-linkedin-job-search/SKILL.md) | Opportunity | Searches and alert specs from criteria; alert-email intake; job-ID identity and source verification | Saved-opportunity triage, job description decoder, recruiter legitimacy check |
| [LinkedIn application route](../skills/okhp3-linkedin-application-route/SKILL.md) | Apply | Easy Apply versus company-site route, file-name check, stop at review, Applied-label semantics | Application action gates, job application completion, submission proof |

No new ranking, drafting, approval or receipt owner is created.

## Lessons carried, by basis

Each package's references mark notes as **field** (seen in supervised use) or
**platform** (general behavior not rechecked during authoring). Field notes
include: hosted browsers refused; temporary restriction after fast reads;
listings missing from or different at the employer site; closed postings still
listed; most strong matches using company-site apply; Open to Work title-list
limits; lazy-loaded sections; save-and-reread discipline; file names visible
to employers; mail notifications that cannot see LinkedIn messages. Easy Apply
step details are platform notes: the field runs stopped before any Easy Apply
was executed.

## Boundaries kept

Alert creation, profile edits and settings need approval for the named item.
Submit, attestations, work-authorization and self-identification answers,
passwords and sign-in stay with the candidate. Unattended runs read mail only
and take no LinkedIn account action.

## Not built

A LinkedIn saved-search or alert *executor* was left out: creating alerts is a
notification-settings change, so the package returns a spec and edits only on
approval. Connection-invitation pacing stays with the Skillz network-plan and
browser-ops packages.

## Evidence and release limits

Source releases with synthetic, author-visible cases marked `not-run`. No live
benchmark, unseen holdout, equilibrium review or host acceptance has been run.
Skillz carries exact mirrors under `career-canon/` with a hash record.
