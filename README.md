# JMY — 서로의 웹으로

A small Korean webring linking JMY members' personal websites and profiles.
Production address: <https://jmy-org.github.io/>.

## Run and check

No package installation or application build is needed. All member content and
navigation are ordinary HTML; the site works without JavaScript.

```sh
python3 -m http.server 8874 --bind 127.0.0.1
python3 scripts/check_site.py
```

Open <http://127.0.0.1:8874/>. The `Site checks` pull-request workflow runs the
same structural, asset, metadata and destination checks. Check mobile and
desktop rendering and keyboard navigation after changing the directory.

## Add or update a member

1. Edit `index.html` and add an `article.member` inside `.members`, following an
   existing entry. Give the heading a unique ID and reference it with
   `aria-labelledby`. Keep the visible name, field, short Korean introduction,
   destination label and host together.
2. Use only the name and work published on the supplied public website. Keep
   descriptions short and specific. If the profile is inaccessible, use the
   supplied public identifier and a neutral destination label. Do not infer
   names, employers or private organization details.
3. Add an original field illustration to `assets/` and use an empty `alt` when
   nearby text already conveys its meaning. Do not use an invented portrait.
4. Set the native anchor's destination to the member's actual HTTPS URL, with
   exactly one `utm_source=jmy-org` parameter. Preserve all other existing query
   parameters and any fragment. Do not add tracking parameters to internal
   navigation, repository links, canonical URLs or metadata. For example,
   `https://example.org/work?lang=ko#projects` becomes
   `https://example.org/work?lang=ko&utm_source=jmy-org#projects`. In HTML source,
   write the query separator as `&amp;`. Replace an existing `utm_source` rather
   than duplicating it. No `utm_medium` or `utm_campaign` is needed.
5. Update `EXPECTED_MEMBERS` in `scripts/check_site.py`, the public evidence
   notes in `DESIGN.md`, and any sharing text if the directory's scope changes.
6. Run the checks, review narrow and wide layouts, then open a pull request.

## Link back from your homepage

Add this ordinary HTML link wherever your personal links live:

```html
<a href="https://jmy-org.github.io/">JMY 멤버들의 홈페이지</a>
```

A text link is enough. Reciprocal links are maintained on each member's own
site; adding a directory entry does not change those sites or claim that they
already link back. No widget, script, account, analytics SDK or badge is required.
The directory stores no visitor data. The member destination receives the
`utm_source` query parameter and may have its own analytics and privacy policy.

## Design and sharing

See [DESIGN.md](DESIGN.md) for the chosen palette, Korean typography, layout,
illustration concept and public content sources. `assets/share.svg` is the
editable source for the 1200 × 630 production `assets/share.png`; regenerate the
PNG when changing the social artwork. The PNG is a site asset, not a validation
screenshot. Keep validation captures outside Git.

## Release

This repository uses GitHub Pages from `main` at `/` (legacy branch source).
Only production is configured; there is no TEST environment (`TEST N/A`).
Pull requests run checks but do not publish a site. Review the exact PR head,
complete required checks, and obtain merge authorization before merging.
Merging site files to `main` can trigger the production Pages build. Verify
the merged revision and the public page after that build completes. Do not
activate or change Pages settings merely to preview a pull request.
