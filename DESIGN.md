# JMY design direction

## Purpose and content

An English-first directory helps visitors discover members through their
public work and follow ordinary links to their own sites. The heading is
"JMY Member Directory". The first viewport contains real members rather than a
full-screen introduction. JMY is the directory name; no private organizational
background or existing reciprocal links are implied.

Each entry starts with the public name, then the field, one or two concrete
sentences about actual work, and the destination domain shown once as a link.
The supplied LinkedIn identifier has no invented biography or filler sentence.
Navigation, contribution guidance, metadata, image alternatives and sharing
artwork use English. The published Korean secondary name retains `lang="ko"`.
Repeated slogans, invitation copy and duplicate destination labels are removed.

## Selected system: connected margins

An editorial index with a large blue chain drawn between the introduction and
the member list. The chain is the single expressive gesture: independent loops
remain distinct while sharing a connection. Member illustrations describe
logistics networks, device signals, a public profile, polymer structures and
scientific hypothesis verification. They
are original SVG line drawings, not portraits or claims about unverified work.

- Paper: `#f5f7fc`, a cool reading surface.
- Ink: `#18243c`, for long-form contrast.
- Link blue: `#2349cf`, for navigation and the chain.
- Mist: `#e4eafb`, for the logistics drawing.
- Sea glass: `#dceee9`, for the device drawing.
- Lilac: `#eee5f5`, for the profile drawing.
- Sand: `#f2e8d8`, for the polymer drawing.
- Ice: `#deedf4`, for the scientific workflow drawing.
- Muted ink: `#536079`, for secondary copy.

Type uses the operating system's sans-serif, with Apple SD Gothic Neo and
Malgun Gothic as Korean fallbacks. There is no remote font request. The title
uses 32–46px with -0.04em tracking; member names use 27px on desktop, 24px at
1050px and below, and 23px at 420px and below. The page body is 16px; biographies
are 15px, or 14px at 420px and below, with 1.75 line height. Fields use 12px,
or 11px on narrow mobile. Visit links use 14px, or 13px on narrow mobile, with
a minimum 44px height. Names retain their published spelling. English text wraps
at normal word boundaries, with overflow protection for long destination URLs.

The page is left-aligned, within 1240px, with 48px desktop outer space. Two
equal columns present five members without implying rank or chronology. The
fifth entry occupies the left column of the final row at the same width as
every other entry; there is no placeholder or oversized featured member. At
760px and below the directory becomes a single column, with a compact drawing
beside each introduction. At 420px and below the illustration column narrows
further; there is no horizontal carousel.
Illustrations scale to 100% of the available column, capped at 130px, including
the 78px narrow-mobile column. Their intrinsic SVG aspect ratios are preserved;
no image is intentionally oversized or cropped to fit the column.

```text
JMY                                     Members / Contribute
JMY Member Directory                    Connected rings
Personal websites and profiles of JMY members.
Network drawing + public name           Device drawing + public name
Field / concrete work / domain link     Field / concrete work / domain link
Profile drawing + supplied identifier   Polymer drawing + public name
LinkedIn / profile link                 Field / concrete work / domain link
Scientific workflow + public name
Field / concrete work / domain link
Contribute / repository guidance and optional link back
JMY                                     GitHub repository
```

## Brief review and restraint

Two columns keep the complete introductions readable. A newspaper-like rule
grid, numbered members and oversized hero were rejected: membership is neither
a ranking nor a sequence. The chain
provides identity; quiet typography and flat illustration fields keep the
actual people and links prominent. Names lead the entries; fields provide
context and factual work replaces promotional or poetic copy. No stock portraits, invented biographies,
card shadows, automatic motion, or JavaScript navigation are used.

## Interaction and access

All destinations are native anchors in the current tab. Domains are the visible
link text; accessible names identify the member and include that visible domain.
The page language is English and the Korean secondary name is tagged separately.
A skip link, semantic
landmarks, ordered heading levels, generous link targets, visible keyboard
focus and underlines support non-pointer use. Illustrations duplicate nearby
text and are hidden from assistive technology. Nothing depends on animation,
hover, color alone, JavaScript, or an external font service. Print styles retain
the visible destination domains without appending duplicate tracked URLs.
The production sharing image has its own text alternative.

## Evidence boundary

Content was checked against the supplied public sites on 2026-12-28:

- <https://juyoungwang.pages.dev/>: public name Juyoung Wang; data science,
  mathematical optimization, machine learning and operations research; Kurly
  delivery territories and order batching; demand forecasting.
- <https://keenranger.github.io/>: public names Hankyeol Kyung and 경한결; AI
  services and device integration; SleepRoutine coach server, SleepHub voice
  agents and Bluetooth lighting control.
- <https://www.linkedin.com/in/kimmj8409>: owner-supplied profile URL. If LinkedIn
  does not expose public content, retain only the URL identifier and profile
  link; do not infer a biography, name, profession or employer.
- <https://jihunahn.com/>: public name Jihun Ahn; DGIST postdoctoral researcher;
  polymer simulation and machine learning for property prediction and inverse
  design, including polymer representations.
- <https://donghyunlee.me/>: public name Donghyun Lee; AI agents for scientific
  discovery in materials science and chemistry; MOF-VERIFY and MIND workflows
  involving literature evidence and computational hypothesis verification.

Private conversations, private organization details and unverified impact
numbers are outside the directory's content scope.
