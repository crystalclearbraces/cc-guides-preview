# newmouth.com study, and the Crystal Clear build that follows it

Staging work. Nothing here is published or linked to her live domains.

## 1. What newmouth.com is

A dental health publisher, not a clinic. Around 600 pages of plain-language guides about teeth, written for patients, each one checked by a named clinician before it goes up. The site makes money from affiliate commission on products it recommends and from advertising. The content is the product, and the trust signals are the business model: named reviewers, dated updates, cited sources, and a visible statement of how they earn.

## 2. What its model depends on

1. **A real clinical reviewer bench.** The home page shows a reviewer strip and "reviewed by 6 dentists and a physician assistant". Every article carries a written-by plus medically-reviewed-by pair with initials and photos. Without real names and credentials the whole thing collapses into content marketing.
2. **Dated updates.** Every page states "Updated <date> · N min read · N sources cited" above the headline. Freshness is the claim.
3. **Cited sources.** Each article ends in a numbered Sources list of journals, specialty bodies and clinical guidance. The list is the proof behind "checked".
4. **A money disclosure that is easy to find.** A bar directly under the bylines says the site may earn a commission, and links to a longer advertising and editorial policy page.
5. **Breadth plus depth.** Topic hubs (Oral Health, Dentistry) hold hundreds of articles; each hub is itself an article-shaped landing page, not a bare index. That is what makes the site rank and what makes it feel like a reference.

Cost to run this model: a clinician's time on every page, a writer, and a discipline of dating and sourcing. It is a content operation, not a website project.

## 3. Page types I opened

- Home
- Topic hub (`/oral-health/`, article-shaped with its own intro, sections and FAQ)
- Long article (`/oral-health/bruxism/`)
- Comparison or "best of" (`/best-clear-aligners/`) with a top picks box, then per-pick blocks of why we like it, what to know, and a specs table
- Cost guide (`/costs/`) with ranges, tables and "what changes the price"
- Quiz (`/clear-aligner-quiz/` style) presented as a candidacy self-assessment with emoji option cards and a progress bar
- Author and reviewer pages (`/author/...`, medical expert team)
- Editorial and advertising disclosure pages
- Machine-readable extras: `llms.txt` and a sitemap of 613 URLs

## 4. The article template, in order

1. Breadcrumb
2. `Updated <date> · N min read · N sources cited`
3. H1
4. One-paragraph lede that answers the question
5. Written by / medically reviewed by, with initials avatars
6. Disclosure bar about commission
7. Two-column body: prose on the left, sticky "In this article" table of contents on the right, back-to-top control
8. Prose built from short sections with callout boxes, tables and bolded takeaway lines
9. Numbered Sources list
10. Reviewer card with credentials
11. Dark footer with the disclosure repeated

## 5. Home page order

1. Hero: serif headline, search field, "reviewed by" avatar badge over a soft product photo
2. "Start with what's going on", six symptom-shaped entry cards, each with a one-line description and an arrow
3. "How we work", three numbered steps, three stats, reviewer grid
4. Buying guides, a ranked 01 to 08 list with read times
5. Costs list beside a dark "two minutes, a few questions" quiz panel
6. Recently updated
7. Browse every topic, six categories with counts
8. Dark footer

## 6. Visual system

Serif display headings against off-white and cream grounds, deep navy panels for the quiz and footer, small pill buttons, generous whitespace, small caps eyebrows above every section heading, and almost no photography outside the hero and reviewer faces.

## 7. The build: page map

Eight pages, built from one Python file, all copy written fresh.

**Home** (`index.html`)
Hero with search and reviewer badge · "Start with what's bothering you" six-card chooser · "Written to be read. Checked before it goes up." three steps plus stats plus reviewer cards · "Start where most people start" guide index with a featured card and ranked list · "Why two quotes for the same smile differ" costs list beside the dark quiz panel · "Recently checked" · "Browse by topic" · dark footer with disclosure.

**Long article** (`guides/how-clear-aligners-move-teeth.html`)
Full newmouth article skeleton: breadcrumb, update line with read time and source count, H1, lede, writer and clinical reviewer pair, disclosure bar, sticky "In this guide" rail, eight sections (what the tray does, how bone lets a tooth move, why 22 hours, first week, what slows treatment, when aligners are not the answer, what to ask at the first visit), numbered Sources, reviewer card, closing call to the self-check.

**Comparison** (`guides/choosing-an-aligner-provider.html`)
Top picks style structure applied to *how to choose a provider* instead of brands, because naming competitors is off limits. Four things that matter, what separates providers, how we assess one, three ways to get aligners, which model suits which case, where the money hides, safety questions, what to do next, sources.

**Cost guide** (`costs.html`)
Why there is no price list, what moves the number, what a quote should include, costs that arrive later, instalments, insurance, questions before signing, sources.

**Self-check** (`self-check.html`)
Five-question candidacy quiz with progress bar, option cards and a result panel that routes to booking or to a "not yet" answer. Plain JS, no data leaves the page.

**Topic hub** (`topics/clear-aligners.html`)
Article-shaped hub: intro, "In this topic" list, guide cards with read times, common questions, the three questions that matter.

**Team** (`team.html`)
The review team, how the clinical check works, what we will not publish, corrections policy, what this site is not.

**About** (`about.html`)
Who we are, how we make money, editorial standards, what we do not do, contact, the process in order, what happens if we get something wrong.

## 8. Brand decision

**Crystal Clear.** Her clear-aligner clinic and lab in Nasr City, with a settled patient identity already recorded: sky blue and lavender, Cairo typeface, logo in a corner, no dominant navy, light lavender backgrounds.

Why: it is the only property in her portfolio whose subject matter is actually dental, so the model transfers without pretending. A dental knowledge site that is not run by a clinic has to borrow authority. Crystal Clear already has the clinicians, the lab and the patients, which is exactly the asset newmouth's reviewer bench is imitating.

**The identity is a skin.** Every page renders from `brand/crystal-clear.json`. Running `python3 build.py --brand alt-brand-example` rebuilds the whole site as a different brand with no markup changes, and any page accepts `?brand=alt-brand-example` for a live colour and name swap. If she wants this on a different property (the whitening store, or a neutral group site), it is a reskin, not a rebuild.

## 9. Where I deliberately did not copy

- **No photography.** Her standing preference for her own sites is original line art over real photos. The reference site's hero is a product photo; this build uses line-art illustrations in the same layout slot.
- **No prices.** newmouth publishes ranges. Crystal Clear's rule is no published prices, so the cost guide explains what moves a quote and what a quote must include instead of quoting.
- **No competitor names.** The comparison page compares *provider models* rather than aligner brands.
- **No commission disclosure.** Crystal Clear is the clinic paying for the site, so the disclosure says that plainly instead of claiming reader support from affiliate links.
- **Clinical positions kept to her own words.** 22 hours a day as the protocol, aligners are lost rather than broken, pregnancy and bruxism do not block treatment, patients addressed in the feminine.

## 10. Placeholders that need her before anything goes public

1. The writer byline "Aya Hassan" is invented. Replace with a real writer, or drop to a single clinical byline.
2. Every entry in the Sources lists is shaped like a real citation but not verified. Each page needs its own real sources.
3. Update dates, read times and counts are set by hand.
4. The quiz result copy is a tone draft, not clinically signed off.
5. Team responsibilities are plausible, not confirmed.
6. "Book a smile assessment" is a dead link until it is wired to the clinic's booking channel.

## 11. Questions for her

1. Is Crystal Clear the right home for this, or should it be a separate editorial brand that the clinic stands behind?
2. Does she want real names and photos of the review team, or initials only?
3. Who writes? A named writer changes the byline pattern on every page.
4. Does she want the self-check to collect anything (phone, email) before showing the result, or stay private to the visitor as it is now?
5. Arabic, English, or both? The build is English right now and the layout is direction-ready.

## 12. How to see it

```
cd /downloads/cc-knowledge-site
python3 build.py
cd site && python3 -m http.server 8000
```

Screenshots of the built pages are in `shots/`, next to screenshots of the real newmouth pages used as the structural reference.
