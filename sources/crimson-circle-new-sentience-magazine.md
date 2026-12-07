# New Sentience Magazine (official archive and articles)

- Source: https://magazine.crimsoncircle.com/
- Archive: https://magazine.crimsoncircle.com/archive/
- Author: Crimson Circle (New Sentience Magazine, formerly Shaumbra Magazine / Shaumbra Monthly). Founder Geoffrey Hoppe; co-founder Linda Benyo; editor Jean Tinder (as listed on the November 2026 welcome page).
- Date: magazine has been published since 2005; current title New Sentience Magazine (the November 2026 welcome page calls it "the same old Shaumbra Magazine you love, now refreshed and updated for this new era").
- Checked: 2026-11-27
- Status: checked against the official site (map, search, and test scrapes)
- Retrieved with: Firecrawl map, search, and scrape

This is an index of official URL patterns for looking up New Sentience, not a reprint of any issue. Use [[skills-drafts/crimson-circle-lookup]] when answering Crimson Circle questions from the magazine.

## URL patterns

- Home (current issue entry): https://magazine.crimsoncircle.com/
- Archive (issues by year back to 2005, plus author index): https://magazine.crimsoncircle.com/archive/
- Monthly table of contents: https://magazine.crimsoncircle.com/series/{month}-{year}/ — example: https://magazine.crimsoncircle.com/series/november-2026/
- Issue welcome page: https://magazine.crimsoncircle.com/{yymm}-welcome/ — example: https://magazine.crimsoncircle.com/2611-welcome/ (November 2026). The welcome page links "READ FIRST ARTICLE," the table of contents, and a "DOWNLOAD PDF VERSION."
- Article pages: https://magazine.crimsoncircle.com/{yymm}-{slug}/ — examples: https://magazine.crimsoncircle.com/2611-join-us-in-the-field/, https://magazine.crimsoncircle.com/2311-21-shaumbra-realizations/
- Author index pages: https://magazine.crimsoncircle.com/author/{kebab-name}/
- Issue landing pages also appear as https://magazine.crimsoncircle.com/{month}-{year}/ (for example /november-2026/). A 2026-11-27 scrape of that form returned only a cover/"START READING" teaser that pointed to the welcome page; prefer `/series/{month}-{year}/` or `/{yymm}-welcome/` for a usable contents list.
- Older issues (especially before the HTML-article format) are often listed on the archive as https://magazine.crimsoncircle.com/shaumbra-monthly-{mmyy}/ (for example /shaumbra-monthly-1205/ for December 2005), sometimes as scrollable PDFs.
- Issue PDFs, when offered, are linked from the welcome page. November 2026 PDF (no tracking parameters): https://magazine.crimsoncircle.com/wp-content/uploads/2026/11/NEW-SENTIENCE-MAGAZINE-–-NOVEMBER-2026.pdf

Search queries that work: `site:magazine.crimsoncircle.com {topic}`; `site:magazine.crimsoncircle.com/{yymm}- {topic}`; `site:magazine.crimsoncircle.com/series/ {month} {year}`.

## Free vs paywalled

On 2026-11-27 the magazine site was freely readable without a login: current and back-issue HTML articles, the archive, author pages, and a downloadable issue PDF on the welcome page. Firecrawl retrieved full article text. No paywall or login wall was observed on these pages. Guest-article guidelines live on support.crimsoncircle.com. This is not a license to republish whole issues in the brain; quote short and exact, and cite the live URL plus a `sources/` receipt.

## Test scrape (2026-11-27)

- Welcome: https://magazine.crimsoncircle.com/2611-welcome/ — published 2026-11-03, freely readable. Identifies the magazine and links the November table of contents and first article.
- Article: https://magazine.crimsoncircle.com/2611-join-us-in-the-field/ — "Join Us in the Field" by Geoffrey Hoppe, November 2026 issue (published 2026-11-03). Firecrawl returned the full article text with no login. See [[sources/new-sentience-2611-join-us-in-the-field]].
- An earlier article receipt is already on file: [[sources/crimson-circle-magazine-21-realizations]].

## Recheck when

- The magazine changes its URL scheme, title, or access model (login or paywall).

## Used by

- [[skills-drafts/crimson-circle-lookup]]
- [[RULES]]
- [[traditions/crimson-circle]]
