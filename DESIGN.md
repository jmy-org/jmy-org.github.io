# JMY design direction

## Purpose and content

A small Korean webring directory helps visitors discover members through their
public work and follow ordinary links to their own sites. The first viewport
must contain real members rather than a full-screen introduction. JMY is the
directory name; no private organizational background is implied.

## Selected system: connected margins

An editorial index with a large blue chain drawn between the introduction and
the member list. The chain is the single expressive gesture: independent loops
remain distinct while sharing a connection. Member illustrations describe
logistics networks, device signals, and a public profile respectively. They
are original SVG line drawings, not portraits or claims about unverified work.

- Paper: `#f5f7fc`, a cool reading surface.
- Ink: `#18243c`, for long-form contrast.
- Link blue: `#2349cf`, for navigation and the chain.
- Mist: `#e4eafb`, for the logistics drawing.
- Sea glass: `#dceee9`, for the device drawing.
- Lilac: `#eee5f5`, for the profile drawing.
- Sand: `#f2e8d8`, for the polymer drawing.
- Muted ink: `#536079`, for secondary copy.

Type uses the operating system's Korean sans-serif: Apple SD Gothic Neo,
Malgun Gothic, then system sans-serif. It avoids a remote font request and
keeps Korean text native to each platform. The introduction uses a heavy,
tightly spaced 52px maximum; member names use 27px; body text uses 16px with
1.75 line height. English names retain their published spelling. Korean copy
uses word-preserving wrapping with overflow protection for long URLs.

The page is left-aligned, within 1240px, with 48px desktop outer space. Two
equal columns expose four members without implying rank or chronology. At
760px and below the directory becomes a single column, with a compact drawing
beside each introduction. At 420px and below the illustration column narrows
further; there is no horizontal carousel.

```text
JMY / 서로의 웹으로                  멤버 / 함께 연결하기
짧은 소개                        두 고리가 맞물린 그림
멤버들의 홈페이지
네트워크 그림 + 공개 이름       기기 신호 그림 + 공개 이름
분야와 구체적 작업 / 방문       분야와 구체적 작업 / 방문
프로필 그림 + 공개 식별자       고분자 그림 + 공개 이름
확인된 프로필 링크              분야와 구체적 작업 / 방문
연결 방식 / 참여 안내
```

## Brief review and restraint

Two columns keep four complete introductions readable. A newspaper-like rule
grid, numbered members and oversized
hero were rejected: membership is neither a ranking nor a sequence. The chain
provides identity; quiet typography and flat illustration fields keep the
actual people and links prominent. No stock portraits, invented biographies,
card shadows, automatic motion, or JavaScript navigation are used.

## Interaction and access

All destinations are native anchors in the current tab. Link labels name the
member or destination, with visible destination hosts. A skip link, semantic
landmarks, ordered heading levels, generous link targets, visible keyboard
focus and underlines support non-pointer use. Illustrations duplicate nearby
text and are hidden from assistive technology. Nothing depends on animation,
hover, color alone, JavaScript, or an external font service. Print styles retain
the destination URLs. The production sharing image has its own text alternative.

## Evidence boundary

Content was checked against the supplied public sites on 2026-12-28:

- <https://juyoungwang.pages.dev/>: public name Juyoung Wang; data science,
  mathematical optimization, machine learning and operations research; Kurly
  delivery territories and order batching; demand forecasting.
- <https://keenranger.github.io/>: public names Hankyeol Kyung and 경한결; AI
  services and device integration; SleepRoutine coach server, SleepHub voice
  agents and Bluetooth lighting control.
- <https://www.linkedin.com/in/kimmj8409>: owner-supplied profile URL. If LinkedIn
  does not expose public content, retain only the URL identifier and a neutral
  profile description; do not infer a name, profession or employer.
- <https://jihunahn.com/>: public name Jihun Ahn; DGIST postdoctoral researcher;
  polymer simulation and machine learning for property prediction and inverse
  design, including polymer representations.

Private conversations, private organization details and unverified impact
numbers are outside the directory's content scope.
