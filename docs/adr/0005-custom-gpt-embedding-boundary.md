# ADR-0005: Custom GPT Embedding Boundary

## Status

Accepted, 2026-06-14. Recorded in this repository on 2026-12-12 from a private
Notion capture record (title only: "Custom GPT Embedding Boundary, Thread
Capture, 2026-06-14") and its 2026-06-15 enrichment addendum.

The boundary itself (link to a Custom GPT, don't embed it) is decided. The
API-proxy assistant described below was the captured recommendation for pages
that genuinely need in-page interaction, but no build decision was taken and no
code exists for it. The later skill-first direction (see Related Decisions)
changes what such a build would wrap; it doesn't reverse the boundary.

## Context

The AskJamie and Glee-fully sites each carry per-GPT explainer pages. In June
2026 those pages were explainer text plus a link out to the GPT in ChatGPT. The
question was whether a visitor could act on the GPT inside the page frame,
through an iframe or a modal, across roughly 75 already-built Custom GPTs.

The common assumption is that a Custom GPT can be dropped into a site the way a
YouTube video, a Typeform or a chatbot widget can. The capture's answer was
categorical: it can't. A Custom GPT is a configured experience that runs inside
ChatGPT. You can send people to it with a direct link, but the conversation
happens on ChatGPT, not on the site owner's domain.

Getting this wrong means planning web features around a component that doesn't
exist, or shipping a fragile workaround that breaks when the host platform
changes its interface.

## Decision Drivers

- **Must**: Plan only around supported, durable integration paths.
- **Must**: Keep assistant packaging (inside ChatGPT) separate from web product
  deployment (on an owned domain).
- **Should**: Reuse the existing GPT instruction and knowledge sets instead of
  re-authoring them.
- **Should**: Keep owned-domain experiences under first-party control of UX,
  routing, auth, telemetry, logging and hosting.

## Considered Options

The capture framed three options. Its assessments are recorded as of June 2026
and were not re-verified for this ADR.

| Option | What it is | Tradeoff |
|---|---|---|
| Official embed | A supported iframe or embed for Custom GPTs | Clean, but it doesn't exist. Link-out only. |
| Unofficial iframe | Frame the public GPT chat URL in a modal on the page | Same-origin and X-Frame-Options fragility plus terms-of-service exposure; breaks on host UI changes |
| API-proxy rebuild | A thin frontend (Next.js or similar) calling the model API, with each GPT's instructions and knowledge passed as system context | Heavier build, but terms-clean, with full ownership of UX, auth, telemetry and hosting |

### Option 1: Official embed

- **Pros**: No build, no maintenance, platform-native.
- **Cons**: Not offered. There's nothing to adopt.

### Option 2: Unofficial iframe

- **Pros**: Fast to try, keeps the visitor on the page.
- **Cons**: Depends on framing behavior the host doesn't support, carries
  terms-of-service exposure, and breaks without notice when the host UI changes.

### Option 3: API-proxy rebuild

- **Pros**: Supported path, first-party control of the whole experience, and
  the existing GPTs become inputs instead of throwaway work.
- **Cons**: Real build and hosting cost, plus the product concerns a GPT used to
  absorb (auth, telemetry, logging, data boundaries).

## Decision

We will **not plan around iframe embedding of a Custom GPT**. Custom GPT links
are external launch targets. Embedded or first-party website assistants are
separate API-backed products.

In practice:

- Use Custom GPTs for ChatGPT-native assistant packaging and distribution.
- Promote them from the sites through a link, button, directory card, launch
  page or documentation page. Keep the link-out card as the default.
- Where embedded interaction genuinely matters, build one reusable API-proxy
  assistant component and parameterize it per GPT from the existing instruction
  and knowledge sets. Don't chase the unofficial iframe.

The reusable formulation from the capture: a Custom GPT is a packaged ChatGPT
experience, not a portable UI component. Link to it from your site; don't
design around embedding it in your site. For an owned-domain assistant, build
or host a separate API-driven interface.

## Rationale

The more control you want over experience, telemetry, user identity, data
boundaries and integration behavior, the less a Custom GPT alone can deliver.
At that point the artifact is an app, agent or assistant service, not a
ChatGPT-native GPT. Treating it that way up front keeps the website roadmap on
supported ground.

The API-proxy route also protects the existing investment. Each GPT's
instruction block and attached knowledge become the system prompt and retrieval
payload for a per-GPT embedded assistant. The build is a wrapper, not a
rewrite, and that's the bridge from "packaged in ChatGPT" to "embedded on my
domain" without re-authoring the catalog.

## Consequences

### Positive

- Site pages stay honest: explainer plus link-out, with no fragile framing.
- One reusable component, if built, serves every GPT that needs in-page use.
- GPT instructions and knowledge stay valuable as source material.

### Negative

- Visitors leave the site to use a GPT unless the API-proxy component exists.
- An owned-domain assistant brings hosting, auth, telemetry and logging work
  that a Custom GPT never required.

### Risks

- Model API usage has a running cost that link-out doesn't. (Inferred; the
  capture names the heavier build but doesn't price it.)
- Custom GPT access depends on the host's account terms and retirement
  schedule, so link-out targets can disappear. The capture's 2026-09-29 source
  note says GPT links remain legacy destinations and that no replacement is
  available until its tested release and access instructions are published.

## Related Decisions

- [ADR-0004](0004-local-capability-workbench.md): the local workbench exports
  skill source and adapter plans; it doesn't host an embedded assistant.
- [Skill-first FoundRy](../skill-first-foundry.md) (owner direction,
  2026-09-27): portable Agent Skills, then host-specific adapters, are now the
  forward product path. If an embedded assistant is ever built, its inputs
  would come from those skill packages as well as the preserved GPT
  instructions and knowledge. (Inferred from the two records together; no
  build decision has been made.)
- [Hybrid capability flywheel](../hybrid-capability-flywheel.md): preserves
  Custom GPT configuration and evidence during the transition.

## References

- Private Notion capture record (title only): "Custom GPT Embedding Boundary,
  Thread Capture, 2026-06-14", with a Claude enrichment addendum dated
  2026-06-15. It cross-references an older private field guide on Custom GPTs
  that states the same boundary.
- Code homes named by the capture, if the API-proxy path is ever chosen: this
  repository and `OKHP3/glee-fully-gpt00-personalizable-tools`. No commit was
  made for it at capture time.
- [AskJamie transition notice](https://askjamie.bot/whats-next/)
- [OverKill Hill: The era of Custom GPTs is ending. The work continues.](https://overkillhill.com/capability-transition/)
