# Changelog

## 2026-12-25 LinkedIn job search

- Update `okhp3-linkedin-job-search` to 0.2.0. Separate supervised search from
  offline alert intake, check Premium insights against candidate evidence and
  verify each authorized save before handing off for review.
- Add a private feedback workflow and an optional offline counter with synthetic
  tests for overlaps, incomplete evidence and individual decisions.

## 2026-12-25 BrandGuard knowledge decisions

- Record two owner decisions: `v01d` knowledge files are canonical across
  BrandGuard with `v01a` kept as history, and Discount Tire stays an archived
  prototype. See the [BrandGuard index](capabilities/brandguard/README.md).

## 2026-12-24 Discount Tire knowledge status

- Record that the archived Discount Tire GPT and plugin carry general
  BrandGuard instructions and none of the 68 preserved knowledge files.
  Compare the `v01a` and `v01d` sets and list the two open owner decisions in
  [knowledge-status.md](capabilities/brandguard/discount-tire/docs/knowledge-status.md).

## 2026-12-24 Enterprise Sleuth audit closeout

- Add a [historical closeout](docs/closeouts/2026-12-24-enterprise-sleuth-bfs-audit-closeout.md)
  for the July audit of the Builders FirstSource variant, and state on its
  family page that the exploration is not affiliated with or endorsed by
  Builders FirstSource.
- State the matching non-affiliation on the CVS Health family page.

## 2026-12-18 Résumé truth and pairing checks

- Lessons from one multi-version tailoring session, written as general rules
  with fictional examples. An outcome stated without an actor no longer gets
  one in a draft, inferred claims stay out, and a draft with open claims is not
  called ready to send (`okhp3-targeted-resume` 1.3.0, with a best-of merge
  procedure and an Actor field in the mapping matrix).
- `resume-evidence-reconciliation` 1.1.0 adds a `widen` disposition for
  understatement, a multi-version review note and a
  [high-risk claim classes](capabilities/resume-representative/skills/resume-evidence-reconciliation/references/high-risk-claims.md)
  reference.
- `okhp3-resume-quality-gate` 0.3.0 (scorer 2026-12-18.1) checks small counts
  of named things ("six models", "an eight-part series"), reports open claims
  beside the grade and lists ownership and understatement among what a score
  cannot see. `okhp3-resume-corpus-perfection` 0.2.3 carries the same scorer.
- `okhp3-interview-follow-up-draft` 1.2.0 adds a
  [paired-attachment check](capabilities/resume-representative/skills/okhp3-interview-follow-up-draft/references/paired-attachment-check.md)
  and keeps quoted history when a connector replaces a draft body.
  `okhp3-career-evidence-canon` 1.1.0 lists artifacts that repeat corrected
  wording. Resume Representative's cover letters follow the same pairing rule.

## 2026-12-18 Career preparation filing

- Route new role, application and interview preparation to the verified
  role-specific résumé folder's direct `supporting-details` child. Keep final
  résumés at the role root and existing records in place.
- Require a verified role directory and fresh JSON filename for decoder
  file output. The template builder now requires an explicit, unused output
  path. See the [filing contract](capabilities/resume-representative/skills/okhp3-career-file-routing/references/filing-contract.md)
  for examples and permission boundaries.

## 2026-12-12 ADR-0005 Custom GPT embedding boundary

- Add `docs/adr/0005-custom-gpt-embedding-boundary.md`, preserved from a
  private capture dated 2026-06-14: Custom GPTs are link-out launch targets,
  not embeddable widgets; owned-domain assistants are separate API-backed
  products, and the API-proxy component stays a recommendation with no build
  decision. The ADR index now lists ADR-0004 and ADR-0005 in its table.

## 2026-12-12 Indeed job board adapter

- Add `okhp3-indeed-job-board` 0.1.0 to Resume Representative: a board adapter
  that routes Indeed profile, résumé file, saved-search and alert, Indeed Apply
  and My Jobs work to the existing neutral packages, with hard authority gates,
  a capability matrix, Indeed rules labeled documented, observed or unverified
  against eleven cited help and developer pages, a board-neutral saved-search
  method, and eight synthetic development evals.

## 2026-12-12 LinkedIn job-search skills

- Add three LinkedIn packages to Resume Representative, all 0.1.0:
  `okhp3-linkedin-candidate-profile` (criteria, profile and master-résumé
  alignment, Open to Work mapping), `okhp3-linkedin-job-search` (search and
  alert specs, alert-email intake, job-ID identity, verification at the
  employer) and `okhp3-linkedin-application-route` (Easy Apply versus
  company-site, stop at review, what the Applied label proves). They route to
  the shared career packages and to Skillz LinkedIn browser ops rather than
  copying them. Synthetic cases only, marked not-run. Release note:
  `capabilities/resume-representative/docs/linkedin-job-search-skills-2026-12-12.md`.

## 2026-12-12 ZipRecruiter job board

- Add `okhp3-ziprecruiter-job-board` 0.1.0 to Resume Representative: one
  package with profile, résumé, search and apply lanes for ZipRecruiter,
  usable through the platform's connector, website or app.
- References: platform facts with evidence labels (help center articles read
  2026-12-12, connector tool contract, a recorded signed-out search test, and
  marked inferences), connector rules with a per-tool gate table, and a
  placeholder search criteria file.
- The apply lane carries the authority rule: drafting is not permission;
  upload, profile change, consent, attestation, submit and employer contact
  each need the candidate's yes for that opening and action; the exact opening
  and file are confirmed before submit and proof is recorded.
- Twelve synthetic development cases (not run) in the job-board eval schema;
  `tests/test_job_board_packages.py` now gates this package too. No unseen
  holdout or live-account run.

## 2026-12-12 Monster job board adapter

- Add `okhp3-monster-job-board` 0.1.0 to Resume Representative: one platform
  adapter with four lanes (profile and visibility, résumé upload, search and
  saved searches, applying), a dated platform-facts ledger that labels every
  fact sourced, observed or unverified, search recipes, an apply-path guide and
  eight synthetic development evals. It routes the career work to the existing
  skills and keeps every upload, alert, application and attestation behind the
  user's yes.

## 2026-12-12 Snagajob job-board adapter

- Add `okhp3-snagajob-job-board` 0.1.0 to Resume Representative. It covers
  profile setup, the board résumé, calibrated search, read-only scheduled scans
  and supervised applying on Snagajob, and routes the method to the existing
  Career Canon packages. Snagajob facts are dated and labeled by evidence
  (public page, partner docs, connector observation, unknown). A board-neutral
  calibration probe set and a search criteria template ship with it.
- Add `tests/test_job_board_packages.py`, a structural gate for job-board
  packages that opt in by name (Snagajob first): metadata, links, JSON, no em dashes, no private
  identifiers, truthful not-run evaluation status.
- Evidence: eight synthetic development cases (not run) and structural tests only. No
  live benchmark, unseen holdout or native-host acceptance.

## 2026-12-12 Direct-apply career skills

- Add three draftable 0.1.0 packages to Resume Representative, drawn from
  lessons in a live direct-apply search and written vendor-neutral:
  `okhp3-posting-verification` (confirm the opening at the employer's source
  before tailoring or applying), `okhp3-agency-representation-gate` (screen a
  third-party recruiter's role and control who may submit the candidate) and
  `okhp3-application-answer-bank` (the candidate's own answers to recurring
  form questions, with sensitivity classes).
- `okhp3-job-application-completion` 0.3.0: a portal-patterns reference and
  development cases A9 to A12 (closed requisition behind a saved draft,
  unknown sign-in identity, placeholder upload names, quick-apply versus
  portal routes). The 0.2.0 benchmark files stay as the record of that release.
- `tests/test_direct_apply_packages.py` adds structural gates for the three
  new packages.

## 2026-12-09 Scanner-clean résumé stamp

- Ship the résumé template as code only. The `.docx` copies left
  `okhp3-targeted-resume`, `okhp3-resume-quality-gate` and
  `okhp3-resume-corpus-perfection`; `build_resume_template.py` writes the
  template on demand. A binary in a public package can't be read by reviewers,
  and Cisco Skill Scanner reports it as unanalyzable, which leaves the scan
  incomplete. A test now refuses `.docx`, `.pdf` and `.zip` files in these skills.
- `resume_stamp.py pdf` accepts only an existing `.docx`, passes LibreOffice an
  absolute path and builds its profile argument without string formatting, the
  same pattern `pfct_tools.pages` uses. Cisco no longer reports
  COMMAND_INJECTION_OS_SYSTEM on it.
- Cross-skill links in `okhp3-resume-generator` and `okhp3-role-master-resumes`
  drop code formatting from the link text, so NVIDIA SkillSpector no longer
  reads the script names as missing bundle files.
- Posting details (requisition, posting link, application date, saved
  description) carry forward only when a revision is for the same opening; a
  record that names another company or title starts clean, and an explicit
  empty value clears an inherited field.
- Documents with different odd and even footers get the stamp on even pages
  too, and the check reports an even-page footer without it.
- The check compares the keywords field with the recorded identifiers, so a
  keyword list fails whatever separator it uses.
- Patch versions: targeted résumé 1.2.1, quality gate 0.2.1, corpus perfection
  0.2.1, generator 0.1.3, role masters 0.3.1.

## 2026-12-09 Résumé template and provenance stamp

- Add a placeholder résumé template (`assets/resume-template.docx`) and a stamp
  script (`scripts/resume_stamp.py`) to `okhp3-targeted-resume` 1.2.0, with
  identical copies in `okhp3-resume-quality-gate` 0.2.0 and
  `okhp3-resume-corpus-perfection` 0.2.0. The stamp puts one visible footer line
  on every page (prepared date and page numbers) and writes organizing values
  into the file's properties only: company, title as posted, requisition ID,
  posting link, the description's file name and hash, application date, status,
  version, parent and a short history. It refuses local paths and keyword lists.
- The quality gate requires a passing stamp before delivery without changing the
  score. `save_pfct` stamps each perfected copy as `hindsight`, names its
  original as parent and keeps the original's application date.
- `okhp3-resume-generator` 0.1.2 and `okhp3-role-master-resumes` 0.3.0 point Word
  output at the shared template and stamp (`master` status for role masters).
- Add a stamp development case to the targeted-résumé and quality-gate evals,
  and `tests/test_resume_stamp.py` (copy parity, template without identity,
  footer, inheritance, path and keyword refusal).

## 2026-12-09 Job description decoder

- Add `okhp3-job-description-decoder` 0.1.0 to Resume Representative: a decode
  file schema, a signal guide, an offline extraction helper with tests and a
  synthetic fixture, and six development evals.
- Add a fact-ledger gate case to the `okhp3-targeted-resume` (1.1.0) and
  `okhp3-resume-generator` (0.1.1) eval sets and align their recorded versions.
- The résumé grader no longer counts a requisition or posting number as an
  unverified claim when the target's folder or file name carries it (for example
  a footer reading "Name | Employer 1719897"). Both grader copies.

## 2026-12-08 Résumé quality layer and portable names

- Add three Resume Representative skills: `okhp3-resume-quality-gate`,
  `okhp3-resume-corpus-perfection` and `okhp3-resume-screen-simulation`.
  `okhp3-targeted-resume` 1.1.0 and `okhp3-resume-generator` 0.1.1 call the gate.
- Rename `okhp3-application-status-reconciliation` to
  `okhp3-application-status-reconcile` (1.6.0) and
  `okhp3-application-submission-evidence` to `okhp3-application-submission-proof`
  (1.1.0) so both fit the 36-character portable package-name limit and can be
  mirrored to Skillz. Behavior is unchanged; dated review records keep the old names.

## 2026-12-06 Technology release review

- Update browser acceptance to Playwright 1.65.3 and record the reviewed
  Node.js 26.14.0, Mermaid 12.4.1, and OpenSSL 4.1.1 releases.

## 2026-11-28 Technology release review

- Update PyYAML to 6.0.4 and record the reviewed npm 12.2.3, Mermaid 12.4.0,
  and LibYAML 0.2.7 releases.

## 2026-11-24 BrandGuard GPT forks

- Route 16 distinct GPTs into 13 organization folders, including both LEGO editions and all three Builders FirstSource editions.
- Preserve the owner-editor configurations, 126 conversation starters and 226 knowledge upload entries. Verify the native skill instructions and release files against their corresponding editor records.

## 2026-11-24 Legacy repository transfers

- Record the 17 owner-selected Enterprise Sleuth and BrandGuard sources in their canonical folders. Each source record gives the original commit, stored Git tree and exact coverage.
- Complete the SCHEELS source tree and historical file index. Add ten Mathews Archery project records and eight earlier versions, and verify both recorded Mathews branch comparisons against the expanded tree.
- Support nested capability destinations and separate public legacy source receipts from ongoing capability graduation and workspace custody.

## 2026-11-17: Career AI resilience evidence contract

- Advance the existing career-resilience companion to draftable 0.2.0 with
  dated source evidence, current-employment checks and explicit incomplete or
  out-of-scope results.
- Require each consequential recommendation to retain its dependent claims,
  disposition, missing evidence, owner and review trigger in summaries and
  handoffs. Preserve the historical 0.1.0 review alongside independent source
  review and adversarial correction evidence.
- Include six development cases and 20 discovery design queries. Career
  prediction accuracy, live behavior and a protected holdout remain unverified.

## 2026-11-09: Interview cue-card candidate

- Add a private-input, evidence-grounded interview cue-card skill and synthetic development cases.
- Record analytical review and defer release claims pending independent review and live evaluation.

## 2026-11-09: Exact destination reconciliation

- Extend integrated application reconciliation v1.5.1 with original-event verification and exact destination readback. Preserve v1.5.0 agency and attempt safeguards.
- Keep historical reviews separate from current analytical integration evidence; no live benchmark or host acceptance claim.

## 2026-11-09: Staffing-agency application reconciliation

- Extend the Resume Representative reconciliation skill v1.5.0, preserving merged attempt-detail safeguards, with separate agency intake,
  end-client handoff and receipt, and applicant interview evidence.
- Deduplicate mirrored correspondence and add synthetic regression cases for
  ambiguous tracker rows, conflicting claims, and stale write preconditions.

## 2026-11-09: Lifetime career reference, role masters and coaching

- Add three 0.2.0 draftable source skills for a canon-derived lifetime career
  reference, role-family resume editions and private coaching engagement records.
- Reuse existing source intake and evidence canon instead of duplicating ledger
  ownership. Preserve evidence status, disclosure boundaries and guarded saves.
- Include synthetic development/discovery cases, independent analytical role
  review and exact Skillz mirror records. Live benchmarks, unseen holdouts and
  native-host acceptance remain unverified.

## 2026-11-09: LinkedIn DM context reconciliation

- Add an exact mirror of the Skillz `okhp3-linkedin-dm-reconcile` 1.0.1
  read-only source candidate to Resume Representative.
- Compose message/request context with existing application-status and career
  evidence workflows; keep sending, tracker writes and submission separate.
- Preserve synthetic evaluations, analytical review limits and complete core
  hash verification. No live connector or unattended-monitoring claim is made.

## 2026-11-09: Interview preparation skill companions

- Add Interview Evidence Map and Interview Questions as draftable Resume
  Representative companions, with 15 synthetic development cases, versioned
  equilibrium review, MIT notices and exact Skillz mirror hashes.
- Keep public-work selection within the evidence-map package and formal
  qualification audits, resumes, learning plans and public posts in their own
  workflows. Preserve source conflicts and distinguish testimony from proof.
- Publish analytical source only. Live behavior, automatic discovery, measured
  uplift, protected holdout and host acceptance remain untested.

## 2026-11-09: Career evidence and preservation skills

- Add portable Work Search Evidence and Career Artifact Audit source packages,
  private runtime templates and synthetic development cases.
- Map recurring career workflows to existing package and PR owners, preserving
  application reconciliation, ranking, submission and interview boundaries.
- Record version-specific analytical review and structural checks separately
  from live benchmarks, unseen holdouts and host installation.

## 2026-11-09: Application reconciliation source boundaries

- Keep different openings and true same-application status conflicts distinct.
- Attribute candidate-reported observations and retain source timezones; add synthetic regressions and an analytical review with no live benchmark claim.

## 2026-11-09: Résumé evidence reconciliation candidate

- Add a read-only Resume Representative companion for reviewing a targeted
  résumé against career masters and prior versions. Record corpus coverage,
  claim lineage, and bounded recommendations with synthetic development cases.
- Preserve the tested Résumé Representative entry point. Source review is
  analytical. Host activation and live evaluation remain open.

## 2026-11-06: Contributor skill reconciliation

- Reconcile the reviewed contributor packages with pinned Skillz source and
  retain its MIT notice.
- Keep raw evaluation outputs in historical source locations, distinguish
  historical receipts from the current package, and refresh the 118-skill catalog.
- Keep dated contributor-source ledger hashes verifiable against exact bytes
  in each source's immutable snapshot as active shared tools evolve.
- Make the Skill Foundry fixture filter package-relative and preserve its
  exact-byte verification contract across platforms.

## 2026-11-06: Capability path rebrand

- Move the AJ01 and AJ02 capability trees to `resume-representative` and
  `professional-portfolio` while retaining their source identities.
- Add navigation-only Enterprise Sleuth and BrandGuard directories.
- Update live navigation, registry destinations, and source verification
  for the shorter capability paths.

## 2026-11-05: AJ02 business portfolio scope

- Clarify that Professional Portfolio supports small-business presentation
  with evidence, honest capacity, and no invented scale or results.

## 2026-11-05: AJ01 repository-strategy thread preservation

- Document the GitHub/local-clone/Notion/ChatGPT/website/YouTube/Ko-fi hybrid
  capability flywheel as a design pattern, aligned to portable skills first.
- Preserve the distinct historical AJ01 repository-creation thread's ledger,
  original drafting outcomes, superseded design decisions and archive hold.
  Keep active migration, source assets and privacy-sensitive material untouched.
- Track verification and owner-controlled integration under FoundRy issue #84.
  No new repository, ChatGPT migration, hosted adapter or site release is claimed.

## 2026-10-19: Replit consolidation execution

- Synchronize the parent Replit workspace with the merged source import and
  record actual revision equality, recovery checks and 99 passing tests.
- Preserve both original local Replit configuration deltas with byte, Git blob
  and SHA-256 verification, separate from immutable GitHub snapshots.
- Keep ignored state, unpublished source history, GPT capture, component reuse
  rights, skill conversion and retirement duties explicit.

## 2026-10-19: AJ01 and AJ02 source consolidation

- Import all 873 tracked files from the two pinned public GitHub snapshots
  under their capability origin/repository directories, preserving original
  bytes and filenames without importing Git history or activating tooling.
- Record SHA-256, Git blob and tree identities, original paths, source pins and
  preserved destinations. Add an offline integrity and ZIP restore check.
- Mark these two registry migrations imported. Keep skill conversion, local
  and Replit reconciliation, component reuse rights and host acceptance open.
- Add capability manifests and separate conversion/loss/acceptance dossiers.
- Document Replit-only work, source rights and GPT-capture gaps, ordered cutover,
  rollback and separate retirement gates. Preserve every private protection.
- Check public-subtree manifests against the registry in the existing Python
  test suite; keep publication and hosted behavior outside structural checks.

## 2026-10-05: Delegated maintenance integration

- Save the public continuation plan and machine-readable duties for all 26
  remaining backlog entries, AF-36, and the full 80,000,000-token allocation.
  Keep private worker evidence outside Git and formal PRD review deferred.
- Use ASCII governance CLI decorations so Windows cp1252 output does not fail
  on success messages, summaries, or the covered invalid-manifest diagnostics.
  Add direct subprocess regressions while preserving validation rules.
- Refresh public Skillz metadata from fixed commit
  `b5309bca91f63d7477d6e1144369e19e4a875932`: 332 current catalog entries plus
  31 historical entries retained with original immutable links. Preserve all
  previously selectable IDs and document the 21 additions and two substantive
  shared-entry changes. No skill bodies or runtime networking are added.
- Preserve the owner's imported Claude Cowork instructions heading.

## 2026-10-05: Replit presentation recovery

- Recover the Replit Agent's avatar/cover alternatives, crawler files and public
  analytics configuration without adding generated provider storage locators.
- Preserve the published workshop artwork, canonical icons and portable-skill
  direction while reconciling the two source histories.
- Guard private workbench HTML, JavaScript and CSS against public analytics.
- Correct the dated F21 coverage assessment using existing browser evidence.

## 2026-10-05: Portable skill integration

- Reconcile the portable skill changes with the published README and presentation assets.
- Require migration metadata on every registry entry and reject contradictory package claims.
- Add regression coverage for missing migration records and all six package kinds.
- Align the workbench data contract and manifest Pages URL with the released surface.


## 2026-09-27: Portable skills and capability subtrees

- Make Agent Skills the default workbench product, preserving legacy drafts.
- Export skill source, conversion review, and explicit plugin/connector plans.
- Define capability subtrees with nine planned migration records and source lineage.
- Keep private capabilities outside the public checkout and enforce public-subtree gates.
- Update schemas, scaffold, contributor guidance, and orientation source. No Pages release.

## Unreleased

- Prefer official HTTPS Ubuntu archive mirrors for the hosted Playwright
  dependency install while preserving the security mirror, package checks, and
  all browser acceptance gates.
- Record OpenSSL 4.1.0 as an upstream observation only; defer installation to
  Python or host distributions and preserve the no-compatibility-claim boundary.
- Update the browser test Playwright pin and matching browser inventory to
  `1.64.1`; retain the release watch and pull request browser acceptance gates.
- Corrected the October 1 technology refresh scope and Python 3.11/3.12 security-line references.
- Reworked the README around the FoundRy experience, working entry links,
  cross-platform startup instructions, and a linked presentation-asset directory.
- Added original AskJamie workshop artwork, social-card metadata, browser and
  home-screen icons, a Safari pinned-tab mark, and a public-site web manifest.
  Kept private authoring separate and Pages publication manual.
- Corrected the live Pages check to the verified lowercase repository path,
  `/askjamie-foundry/`; the former mixed-case URL returned 404.

- Recovered seven completed Replit commits with preserved history: clearer
  draft recovery identities, safe rapid project switching, a pinned mentor
  deferral record, and manual Pages content verification and recovery guidance.
- Made public artifact tests use the active Python interpreter and loopback
  test servers. Browser checks now await the saved message and delayed project
  response instead of accepting timing-dependent results.

- Audited application, test, CI, documentation and host technology versions
  against primary stable-release sources, with separate Windows/Replit evidence.
- Added daily browser dependency update coverage, daily release-audit reports,
  and weekly compatibility checks including the latest stable Python. Kept
  owner-reviewed merges, private runtime state and manual Pages publication.

- Reject non-mapping approval records without crashing the governance report,
  remove the approval unknown once verified, preserve zero-valued draft revision
  metadata, and explicitly close persistent browser contexts before reopening.

- Recovered fourteen additional Replit commits through a checksum-verified Git
  bundle and retained their history for fast-forward synchronization.
- Fixed Windows restore-location evidence and used the active Python interpreter
  for the hosted-isolation proof. Kept its provider certification blocked.
- Made the browser evidence workflow test compatible with reviewed action
  upgrades and documented the separate authentication and protected-main paths.

- Adopted the owner's solo-maintainer merge policy: zero external approvals,
  while retaining mandatory PRs, strict CI, administrator enforcement, and
  protection against force pushes and branch deletion.

- Recovered ten pending Replit commits through a preserved Git bundle and a
  protected-main PR; documented the workflow-authorized transfer procedure.
- Fixed the missing Python heredoc terminator in browser acceptance CI and
  synchronized agent guidance with the public/private surface boundary.
- Made the public artifact build result consistent across Windows and POSIX.
- Fixed review findings in backup size limits, revision/evaluation validation,
  maximum-length duplicate naming, and browser evidence punctuation.

- Added an evidence-led mentor parity matrix and made the public Pages
  orientation artifact distinct from the private loopback authoring workbench.
- Added a regional governance audit design with explicit evidence tiers,
  protected-client checks, registry immutability, and owner-scoped approval.
- Added confirmed project duplication/deletion and versioned, validated,
  transactional backup/import recovery controls.
- Added a design-only hosted authoring boundary covering authentication,
  workspace routing, client-record isolation, backup retention, and the
  evidence required to prove that private state and generated packages cannot
  leak. No hosted runtime or provider integration was added.

All notable changes to **AskJamie FoundRy** are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

- Recovered F17-F20 onboarding, validated synthetic pilots and controlled Skillz
  refresh guidance; corrected the README public-source description.
- Protected `main` with required review approval and the supported-Python
  compatibility check; documented the merge policy and ensured the check runs
  for every pull request targeting `main`.


### Collaboration and repository visibility
- Added shared task ownership and handoff instructions for ChatGPT/Codex,
  Claude, Copilot, and Replit, with cost-conscious routing and validation reuse.
- Recorded the owner's intentional public source-repository visibility while
  preserving private child defaults, draft state, and graduation controls.


### Added
- Local AskJamie capability workbench with durable drafts, decision preview,
  evidence records, Skillz references and governed repository-package exports.
- Seven-element universe research, implementation contract and operating guide.
- Application and privacy regression checks in the compatibility workflow.

### Fixed
- Enterprise Sleuth variants can export with their required aj03 code while
  duplicate repository names and incorrect variant codes remain blocked.
- Restricted local POSIX state permissions and rejected non-finite draft numbers.
- Corrected Skillz search-field styling and the registry validator return annotation.
- Registry validation now invokes its schema and rejects inconsistent protected
  entries; conversation-design and RAG families align with the manifest schema.


### Changed
- Clarified OverKill as the centroid and baseline, its intentionally public
  Found-Ry as mentor pattern, and reciprocal mentoring among regional Found-Rys.
- Reconciled relay documentation and registry notes with the 2026-07-27 removal
  of historical AJ01 and BRG00 staged content.
- Removed the obsolete `scripts/manifest-audit.py` validator and repaired the
  lightweight FoundRy posture reports to use current repository paths.
- Removed the raw Foundry evaluation workspace after preserving its historical
  aggregate evidence, and refreshed the local skill catalog from 18 to 50 skills.
- Removed the obsolete duplicate `okhp3-repl-repo-janitor copy` skill snapshot;
  the maintained `okhp3-replit-repl-janitor` package is the canonical successor.
- Added a scoped AskJamie repository and local-clone inventory, including the
  canonical-remote versus legacy-origin reconciliation finding.
- Added `docs/technology-inventory.md`, pinned Python dependencies, an active
  compatibility workflow, and weekly Dependabot tracking for Python packages
  and GitHub Actions.
- `AGENTS.md` aligned with the current relay structure, validation commands,
  visibility controls, and known script gaps.
- `CLAUDE.md` retained as a short pointer to the canonical `AGENTS.md` guide.
- `replit.md` corrected to distinguish repository metadata from staged workflows.

---

## [0.6.0] — 2026-08-03

### Added
- **`docs/adr/` scaffold** — ADR directory required by the `architecture-decision-records`
  skill: `README.md` index, `template.md`, and three founding ADRs:
  - `0001-relay-repository-pattern.md` — why this is a governance relay, not an app
  - `0002-agents-md-as-ai-context-file.md` — AGENTS.md chosen over CLAUDE.md; rationale
  - `0003-uppercase-skill-md-naming.md` — SKILL.md/README.md uppercase convention

### Fixed
- **Skill frontmatter — `description: >-` parser issue** — `>-` YAML block scalar
  caused three skill descriptions to render as the literal string `>-` in the catalog.
  Fixed to `>` in `okhp3-custom-gpt-builder`, `okhp3-custom-gpt-readiness`, and
  `okhp3-gpt-skill-conversion-plan`.
- **Skill frontmatter — missing version warnings** — `architecture-decision-records`
  and `frontend-design` had no `metadata.version`; added `metadata.version: "1.0.0"`
  to both. Catalog now runs with zero warnings.

### Verified
- **`okhp3-skill-promotion` mirror** — byte-for-byte exact (`exact: true`, all 9 files
  with matching SHA-256 hashes). No sync required.
- **Skill catalog** — refreshed to 18 skills, zero errors, zero warnings.
- **18-skill compliance audit** — reviewed all Agent Skills against repo structure;
  3 N/A (no UI/React code), all others pass or have been remediated.

---

## [0.5.0] — 2026-06-23

### Added
- `AGENTS.md` §11 Writing and Style Rules — merged from `CLAUDE.md`: no em dashes,
  punchy-line preservation, ROY verbosity principle, AutoCAD R10 lock.
- `AGENTS.md` §12 Project Context — merged from `CLAUDE.md`: Notion Anchor URL,
  local workspace paths (Windows + Mac), and related repository links.

### Removed
- `CLAUDE.md` — contents merged into `AGENTS.md` §§11–12; file deleted.

---

## [0.4.0] — 2026-06-04

### Added
- **Per-folder README / ABOUT files (11 new documents):**
  - `_template/ABOUT.md` — meta-description of the scaffold folder (preserving
    `_template/README.md` as the child-repo template placeholder)
  - `archive/README.md` — overview of both staged capabilities, graduation process
  - `assets/README.md` — shared brand assets structure and usage rules
  - `docs/README.md` — index of all 5 governance documents and workflows staging dir
  - `gpt-aj01-askjamie-resume-representative/README.md` — legacy folder orientation,
    redirect to canonical archive copy, AJ01 capability overview
  - `okhp3-brandguard-sentinel/README.md` — legacy folder orientation with BFS
    firewall notice, redirect to canonical archive copy, BRG00 capability overview
  - `registry/README.md` — registry table (9 repos), status values, how to add entries
  - `schemas/README.md` — schema summaries, validation commands, upgrade procedure
  - `scripts/README.md` — expanded to document all 7 scripts with usage examples

### Changed
- `README.md` — "Repository Structure" section replaced with "Repository Catalog":
  four subsections (Governance and Infrastructure, Capability Efforts Staged for
  Graduation, Legacy Folders, Root Files), each with links to per-folder READMEs.
- `assets/brand/README.md` — removed stale note about brand files being at root
  (they have been moved to `assets/brand/` and the root copies removed).

### Removed
- `askjamie-brand-standards.docx` (root) — duplicate of `assets/brand/` copy; removed.
- `askjamie-brand-standards.pdf` (root) — duplicate of `assets/brand/` copy; removed.

---

## [0.3.0] — 2026-06-04

### Added
- `scripts/normalize_filenames.py` — canonical filename normalization utility.
  Converts ™, —, é, &, ,, #, (, ), ' and other non-standard characters to
  ASCII-compliant kebab-case slugs. Supports dry-run (default) and `--apply`,
  `--recursive`, `--ascii-only`, `--include-dirs`, and `--exclude-path` flags.
  Fixed NFKD transliteration so accented letters (é → e) are retained rather
  than dropped. Preserves `PRESERVE_NAMES` list (README, CHANGELOG, AGENTS, etc.)
  and Windows-reserved basename guard.

### Changed
- **Full filename normalization pass — 74 renames applied across the repository.**
  All file and folder names now comply with GitHub and Replit naming best practices
  (ASCII only, kebab-case separators, no special shell/URL characters):
  - Root: `askjamie™-brand-standards.*` → `askjamie-brand-standards.*`
  - Legacy folder: `gpt-aj01-askjamie™-—-résumé-representative/` →
    `gpt-aj01-askjamie-resume-representative/`
  - Legacy folder: `OKHP3-BrandGaurd-Sentinel/` → `okhp3-brandguard-sentinel/`
    (also corrects "Gaurd" → "Guard" typo)
  - Legacy subfolder: `BFS-Framing-Intelligent-Futures/` →
    `bfs-framing-intelligent-futures/`
  - `archive/aj01-resume-representative/hr_guidebook_2025-(1).pdf` →
    `hr_guidebook_2025-1.pdf`
  - `archive/brg00-builders-firstsource/##-builders-firstsource-gpt-—-core.md` →
    `builders-firstsource-gpt-core.md`
  - All 32 knowledge files in `archive/brg00-builders-firstsource/knowledge/` and
    `okhp3-brandguard-sentinel/bfs-framing-intelligent-futures/knowledge/`:
    `&` → `and`, `,` → removed, `'` → removed, `—` → `-` in every filename.

---

## [0.2.0] — 2026-06-04

### Added
- `_template/` — complete child repo starter scaffold with all required files
  and directory structure per AGENTS.md §5.
- `registry/index.yaml` — authoritative catalog of all governed child repos.
- `registry/triage.md` — triage and intake log for new repo candidates.
- `schemas/manifest.schema.yaml` — YAML schema for child repo manifests.
- `schemas/registry.schema.yaml` — YAML schema for registry entries.
- `docs/relay-design.md` — relay architecture and design rationale.
- `docs/governance.md` — full governance reference for this FoundRy.
- `docs/naming-conventions.md` — naming rules and pattern reference.
- `docs/ecosystem-map.md` — visual and textual map of the OKHP3/AskJamie universe.
- `docs/migration-guide.md` — guide for migrating pre-standard repos.
- `.github/ISSUE_TEMPLATE/` — issue templates for capability requests, registry
  updates, governance changes, and bug reports.
- `.github/PULL_REQUEST_TEMPLATE.md` — standard PR checklist.
- `.github/workflows/validate-manifests.yml` — CI check for manifest schema.
- `.github/workflows/registry-lint.yml` — CI lint for registry index.
- `.github/CODEOWNERS` — code ownership assignments.
- `manifest.yaml` — self-describing manifest for this FoundRy relay.
- `LICENSE.md` — proprietary license declaration.
- `.gitignore` — comprehensive gitignore for the repo's toolchain.
- `.editorconfig` — editor consistency settings.
- `scripts/validate-manifest.py` — CLI tool for manifest schema validation.
- `scripts/check-registry.py` — CLI tool for registry health reporting.
- `assets/brand/` — directory for shared AskJamie™ brand assets.
- `archive/` — organized home for legacy and pre-standard content.

### Changed
- `README.md` — substantially expanded: ecosystem diagram, structure table,
  capability family index, quick-start instructions, and cross-links.
- `CHANGELOG.md` — reformatted to Keep a Changelog standard.
- Legacy content folders reorganized under `archive/` with proper READMEs.

---

## [0.1.0] — 2024-01-01

### Added
- Established FoundRy relay governance.
- Added repository purpose and inheritance model (`README.md`, `AGENTS.md`).
- Reserved template, registry, schema, and documentation structure in `AGENTS.md`.
- Initial `CHANGELOG.md`.

---

[Unreleased]: https://github.com/OKHP3/AskJamie-FoundRy/compare/v0.5.0...HEAD
[0.5.0]: https://github.com/OKHP3/AskJamie-FoundRy/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/OKHP3/AskJamie-FoundRy/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/OKHP3/AskJamie-FoundRy/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/OKHP3/AskJamie-FoundRy/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/OKHP3/AskJamie-FoundRy/releases/tag/v0.1.0

## 2026-09-20: Historical review repairs

- Isolate browser-local draft recovery from canceled or failed project loads.
- Exercise synthetic assistant and decision pilots with real authored evaluation cases.
- Clean rejected export archives, use a separate reusable preview port, and correct stale-save and accessibility guidance.
- Audit dependency and workflow input changes in pull requests.
- Bind branch deletion plans to the reviewed remote commit and protect checked-out branches.
- Reject mixed native telemetry runs/configurations and correct project-local runner documentation.
