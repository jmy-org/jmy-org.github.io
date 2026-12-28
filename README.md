# JMY Member Directory

An English-first directory linking JMY members' personal websites and profiles.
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
   existing entry. Give the article a permanent name-based ID and the heading
   a unique ID referenced with `aria-labelledby`. Link the name to the article
   fragment, preserving existing fragments when fields or destinations change.
   Put the public name first, followed by the field and one
   or two concrete English sentences about the member's work. Show the domain
   once as the visit link, with a member-specific accessible name. Tag any
   secondary name in another language with the appropriate `lang` attribute.
2. Use only the name and work published on the supplied public website. Keep
   descriptions short and specific. If the profile is inaccessible, use the
   supplied public identifier and profile link without a filler biography. Do not infer
   names, employers or private organization details.
3. Keep the text-only register and supplied order. Update the visible member
   count, entry indices and inert JSON-LD ItemList to match. Do not invent
   portraits, affiliations or credentials.
4. Set the native anchor's destination to the member's actual HTTPS URL, with
   exactly one `utm_source=jmy-org` parameter. Preserve all other existing query
   parameters and any fragment. Do not add tracking parameters to internal
   navigation, repository links, canonical URLs or metadata. For example,
   `https://example.org/work?lang=ko#projects` becomes
   `https://example.org/work?lang=ko&utm_source=jmy-org#projects`. In HTML source,
   write the query separator as `&amp;`. Replace an existing `utm_source` rather
   than duplicating it. No `utm_medium` or `utm_campaign` is needed.
5. Update `EXPECTED_MEMBERS` and `EXPECTED_ENTRIES` in `scripts/check_site.py`, the public evidence
   notes in `DESIGN.md`, and any sharing text if the directory's scope changes.
6. Run the checks, review narrow and wide layouts, then open a pull request.

## Link back from your homepage

Add this ordinary HTML link wherever your personal links live:

```html
<a href="https://jmy-org.github.io/">JMY Member Directory</a>
```

A text link is enough. Reciprocal links are maintained on each member's own
site; adding a directory entry does not change those sites or claim that they
already link back. No widget, script, account, analytics SDK or badge is required.
The directory stores no visitor data. The member destination receives the
`utm_source` query parameter and may have its own analytics and privacy policy.

For a direct link to your own entry, use its permanent address:

| Member | Entry |
| --- | --- |
| Juyoung Wang | <https://jmy-org.github.io/#juyoung-wang> |
| Hankyeol Kyung | <https://jmy-org.github.io/#hankyeol-kyung> |
| kimmj8409 | <https://jmy-org.github.io/#kimmj8409> |
| Jihun Ahn | <https://jmy-org.github.io/#jihun-ahn> |
| Donghyun Lee | <https://jmy-org.github.io/#donghyun-lee> |

The member names expose these links in the directory. Each entry retains its
onward link to the member's work. For example, an optional link beside the
personal links on Hankyeol's homepage could read `JMY Member Directory` and
point to `#hankyeol-kyung` at the address above. This is a proposal; the directory
does not modify personal sites or claim reciprocal links already exist.
Existing directory-to-site UTM links, descriptive search metadata and native
backlinks make both directions clearer without adding a tracking service.

## Design and sharing

See [DESIGN.md](DESIGN.md) for the chosen palette, typography, editorial layout,
index composition and public content sources. `assets/share.svg` is the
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
