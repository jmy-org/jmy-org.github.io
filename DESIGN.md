# JMY — The Index

## Purpose

Make it easy to find a person by name, research interest or practical work, then
visit their public website. The visual reference is a carefully typeset Korean
graduate seminar reader: an editorial index, generous margins and precise rules.
This is a design reference, not a claim about members' degrees or institutions.
English is primary. Retain the supplied Korean name with `lang="ko"`.

## Composition

Use a centered 1120px canvas at 1440px, with a quiet 64px header. Below it, a
12-column composition places JMY, a short introduction, the five-member count
and contribution link in the left four columns. The right eight columns hold
the directory. A large full-screen hero would delay the people visitors came
to find; introductory copy stays short.

Each member is a horizontal register entry separated by a 1px rule. A small
01–05 index marks the supplied order, without implying rank. The serif name is
a native link to that member's permanent fragment. Research areas, the original
factual biography and one underlined destination follow. The handle-only
LinkedIn entry has its supplied label and destination, with no invented text.
No cards, illustrations, gradients, portraits, filters or animation.

At 767px and below, use a single column and a compact introduction, 20px side
margins and 24px entry padding. At 320px, use 16px margins. At 360×640, the first
member must be completely visible; at 1440×900, at least three entries must be
complete. Do not achieve this by truncating biographies or shrinking body text.

## Typography and color

Use local fonts only: Georgia for English serif headings and names, with
`AppleMyungjo`, `Batang` and serif as Korean fallbacks; the operating system
sans-serif with `Apple SD Gothic Neo` and `Malgun Gothic` for body/UI; and
`ui-monospace`, `SFMono-Regular`, `Consolas`, monospace for indices and domains.
Source Serif 4 and IBM Plex informed the serif/sans/mono hierarchy, but requiring
new remote fonts would add a service dependency to a small static directory.

| Role | Desktop size / line height | Mobile size / line height |
| --- | --- | --- |
| JMY display | 76px / 1 | 40px / 1 |
| Directory title | 24px / 1.3 | 22px / 1.3 |
| Member name | 28px / 1.2 | 25px / 1.2 |
| Introduction | 16px / 1.65 | 15px / 1.6 |
| Biography | 16px / 1.65 | 16px / 1.65 |
| Research area | 13px / 1.6 | 13px / 1.6 |
| Domain and index | 12px / 1.6 | 12px / 1.6 |

Paper `#FAFAF7`; primary ink `#16181D`; secondary ink `#505660`; academic blue
`#1F3A8A`; rules `#D6D7D1`. Use an 8px spacing rhythm, 48px main column gap,
24px entry padding and 12–16px within entries. Maintain readable body measures
around 60 characters. Names have restrained negative tracking; body copy does
not. Quiet serif/sans contrast and purposeful spacing counter excessive dryness.

## Editorial and link contract

Preserve all five supplied entries in order, every original fact and all five
exact tracked destinations. Do not infer affiliations, degrees, names,
publications or photographs. Keep exactly one `utm_source=jmy-org` on each
member destination and no additional tracking parameters. Native links open in
the current tab. Existing `#members`, `#connect` and heading IDs remain valid.

Permanent member addresses use `#juyoung-wang`, `#hankyeol-kyung`, `#kimmj8409`,
`#jihun-ahn` and `#donghyun-lee`. Underlined names expose these shareable links;
their accessible names explain that they link to the directory entry. Do not
change an established fragment when a person's field or destination changes.

## Discovery and sharing

Retain the clear title `JMY Member Directory`, canonical root URL and subject-rich
English metadata. The visible introduction names the directory's actual fields.
Provide truthful JSON-LD `ItemList` with the five names and permanent entry URLs;
do not invent an organization, credentials or a verified identity for LinkedIn.
The 1200×630 OpenGraph/Twitter image uses the same paper, serif title and ruled
index; include a matching English text alternative. Keep sitemap and robots
pointing to the canonical root, without fragment duplicates.

Suggest, without editing personal sites, a JMY link beside existing personal
links, pointing directly to the member's entry. JMY already supplies the onward
tracked link to each personal site. In particular, the inspected Hankyeol
homepage has no JMY backlink yet. Reciprocal descriptive text links provide a
concrete route in both directions without analytics SDKs, widgets or accounts.
Search ranking and referral growth are expected benefits, not measured results.
The smallest useful check is whether a reader can find a relevant member and
open their work from the links; existing destination-side aggregate reporting,
if already available to an owner, may later show JMY referrals.

## Access and verification

Semantic landmarks and headings, a first-Tab skip link, visible 3px focus rings,
underlines and minimum 44px link targets support keyboard and touch use. All
content is present without JavaScript. JSON-LD is inert metadata, not executable
code. No external font request, tracker, storage, new service or visitor data.

Verify the original facts and exact destinations; all fragments and metadata;
canonical, robots and sitemap; 320/390/1440 layouts and before/after captures;
360×640 first-entry visibility; 200% zoom/reflow; keyboard order and activation;
44px targets; WCAG AA text contrast; and axe results. Report live destination
restrictions separately (LinkedIn returned HTTP 999 in the baseline check).
Keep validation captures outside Git. Print retains names, facts and domains.

## Why these proposals were selected

- **Astra:** adopt the scholarly register, serif names, hairline separation and
  equal dignity for sparse entries. Its 80px title and large introductory band
  would delay the list, so use a short introduction instead.
- **Fable 5.2:** adopt The Index's four/eight-column composition, 01–05 rhythm,
  serif/sans/mono hierarchy, paper/ink/blue palette, typographic share image and
  ItemList. Keep original biographies and existing destination labels intact.
- **Neon:** adopt the compact mobile header, stacked entries and 44px targets.
  Do not add its optional filter or custom font service: five native entries
  are already easy to scan and should have no runtime dependency.

The strongest objection is an overly dry academic appearance. Distinct serif
names, warm paper and comfortable reading space give the people presence
without manufacturing institutional prestige. Success is a clearer path from
names and fields to real work, not a claim of academic membership or impact.

## Evidence and release boundary

The factual baseline remains the supplied public content from
`juyoungwang.pages.dev`, `keenranger.github.io`, `jihunahn.com` and
`donghyunlee.me`, plus the owner-supplied `linkedin.com/in/kimmj8409` identifier.
Existing Jihun/DGIST and Juyoung/Kurly statements are preserved supplied facts;
no new credentials are asserted. Astra and Neon were read from the saved oracle
outputs; Fable's completed retry and synthesis were relayed by the coordinator.

This document is the first standalone signed commit. Implementation follows
in a separate commit. The authorized endpoint is a reviewable local candidate;
no push, PR publication, merge or deployment. Pages currently serves `main` at
`/` with no TEST deployment (`TEST N/A`). Later publishing must retain local
review, ordinary PR, PR-head review/checks and separately authorized release.
