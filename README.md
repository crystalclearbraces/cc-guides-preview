# Crystal Clear Guides: staging preview

Live: https://crystalclearbraces.github.io/cc-guides-preview/

A static dental knowledge site built on the structure of newmouth.com and filled with Crystal Clear's own subject matter, voice and visual identity. No newmouth text, images, logos or code were reused; every page is written fresh. Nothing here is published to any of the clinic's domains.

## What is in this repo

```
build.py                     the whole site generator: templates and copy, one file
brand/crystal-clear.json     the brand this build renders as
brand/alt-brand-example.json a second brand, to prove the switch works
index.html                   generated: home
guides/how-clear-aligners-move-teeth.html      generated: long article
guides/choosing-an-aligner-provider.html       generated: comparison
costs.html                   generated: cost guide
self-check.html              generated: five-question self-check
topics/clear-aligners.html   generated: topic hub
team.html                    generated: review team
about.html                   generated: about and funding
assets/styles.css            hand written, not generated
assets/site.js               hand written: mobile menu, runtime brand swap, quiz
assets/fonts/                Cairo, self hosted
assets/brands.json           generated from brand/*.json
robots.txt                   generated: disallow all
REPORT.md                    the study of newmouth.com and the decisions behind this build
```

The generated HTML is committed so the host can serve this repo directly. `build.py` is the source of truth: hand edits to the HTML are overwritten by the next build.

## Build

```
python3 build.py            # writes into ./site
python3 build.py --out .    # writes into this directory, in place
```

Rebuilding in place reproduces the committed HTML byte for byte. Only Python 3 standard library is needed.

## Switch the brand

```
python3 build.py --out . --brand alt-brand-example
```

Or, without rebuilding, add `?brand=alt-brand-example` to any page URL: `assets/site.js` reads `assets/brands.json` and swaps the colour custom properties, the display weight and the brand name. The copy does not change at runtime; a real rebrand means editing the copy in `build.py` as well.

To add a brand: copy `brand/crystal-clear.json`, change the values, keep the same keys. The build ships every brand file it finds into `assets/brands.json`.

## Placeholder: read this before anything goes public

1. **The clinical content is a draft.** Nobody has checked it. Every page carries a strip saying so.
2. **Reviewers are unassigned.** The reviewer cards and the team page say "to be appointed" on purpose. Do not put a real clinician's name on a page until that person has agreed to review it and has actually read the page.
3. **No sources are cited.** Earlier drafts carried shaped-but-unverified citation lists; they were removed. Each page needs real sources before it goes live.
4. **No dates anywhere.** Update dates, read times and source counts were removed rather than invented. Add them when they are true.
5. **"Book a smile assessment" is a dead link.** Wire it to the clinic's booking channel.
6. **The search box is decoration.** There is no index behind it.
7. **The self-check result copy is a tone draft**, not clinical sign-off.
8. **Only these eight pages exist.** Nav entries that imply whitening, braces or kids' pages are not built.
9. **No prices are published**, by design. The cost guide explains what moves a quote instead.

## Hosting notes

- This is GitHub Pages on the `crystalclearbraces` account. Pages on this plan requires a **public repo**, so the source is visible to anyone with the URL. Never commit a secret, a patient detail or anything private here.
- Every page carries `<meta name="robots" content="noindex, nofollow">`.
- `robots.txt` at `/cc-guides-preview/robots.txt` disallows everything, but crawlers only read robots.txt at the host root, which belongs to a different repo on this account. The meta tag is what actually keeps this out of search. A real robots.txt needs either the user-site repo or a subdomain of one of the clinic's own domains.
- To redeploy: rebuild, then replace the contents of this repo's `main` branch with the regenerated files. The GitHub token is in the vault as "GitHub crystalclearbraces (push token)".
