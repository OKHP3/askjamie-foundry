# Discount Tire knowledge status

Checked 2026-12-24 against FoundRy main `a4b5002`. This describes the preserved files and the archived configuration. The live GPT and plugin were not opened, and the accuracy of the knowledge files was not checked.

## The assistant does not use this corpus

The [archived editor configuration](../origin/gpt-config/g-694acda6b8908191a3872f005dc764ed/config.json) lists one knowledge upload, a PNG. Its instructions are the general BrandGuard set and do not mention Discount Tire. The archived plugin release has the same instructions and the same PNG.

The [knowledge folder](../origin/repository/knowledge/) holds 68 files: 17 topics, two versions each, in DOCX and PDF. None are attached. Treat this capability as research plus a design, not a working Discount Tire assistant.

The archived Coca-Cola, SCHEELS and Mathews Archery GPTs show the same single-PNG configuration.

## v01a and v01d

- The DOCX files record creation dates of 2026-01-02 for `v01a` and 2026-01-10 for `v01d`.
- Nine archived BrandGuard GPTs across eight brands attach `v01d` files. None attach `v01a`.
- The two sets are separate drafts. Neither contains the other, so keep both.
- The owner declared `v01d` canonical on 2026-12-25. See the decisions below.

| Key | Topic | v01a words | v01d words | Identical paragraphs |
| --- | --- | ---: | ---: | ---: |
| KNOW01 | Founding and Corporate History | 4,094 | 3,541 | 3 |
| KNOW02 | Mission Vision and Brand Philosophy | 3,680 | 3,023 | 1 |
| KNOW03 | Product Lines or Services | 5,447 | 5,088 | 3 |
| KNOW04 | Consumer Demographics and Market Reach | 5,080 | 3,666 | 2 |
| KNOW05 | Financials or Ownership or Stock Performance | 3,859 | 5,603 | 2 |
| KNOW06 | Sustainability and ESG Commitments | 4,799 | 4,094 | 5 |
| KNOW07 | Innovations and Technologies | 6,497 | 6,081 | 7 |
| KNOW08 | Partnerships and Acquisitions | 4,165 | 6,120 | 7 |
| KNOW09 | Marketing and Slogans | 5,366 | 5,531 | 3 |
| KNOW10 | Customer Experience and Loyalty Programs | 5,037 | 5,264 | 1 |
| KNOW11 | Challenges Risks and Industry Headwinds | 4,835 | 3,626 | 1 |
| KNOW12 | Competitive Positioning and Landscape | 4,840 | 6,098 | 2 |
| KNOW13 | Media Coverage and Public Perception | 4,109 | 5,157 | 0 |
| KNOW14 | Future Outlook and Strategic Trends | 6,125 | 4,900 | 4 |
| KNOW15 | Product Identification and Comparison Module | 5,120 | 3,539 | 1 |
| KNOW16 | FAQ or Knowledge Recap File | 4,369 | 4,788 | 2 |
| KNOW17 | Reputational Liability Inoculation | 5,055 | 4,470 | 13 |

Counts come from the text of each DOCX body. Identical paragraphs are distinct non-empty paragraphs that match exactly.

## Owner decisions, 2026-12-25

1. This stays an archived prototype. No Discount Tire assistant is planned.
2. `v01d` is canonical for the BrandGuard family. `v01a` is retained as history.

Canonical means the version to use first. It does not mean the facts were checked.
