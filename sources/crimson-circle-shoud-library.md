# Crimson Circle monthly webcasts and Shoud transcripts

- Source (Channel Library): https://www.crimsoncircle.com/library
- Monthly webcast page: https://www.crimsoncircle.com/events/monthly-webcast
- Author: Crimson Circle / Adamus Saint-Germain, channeled through Geoffrey Hoppe; Linda Benyo also features in the monthly webcast
- Date: free monthly Shouds, usually the first Saturday of the month (the December 2026 date on the upcoming-events listing was December 12, a Christmas webcast, so check the calendar rather than assuming the first Saturday). After the live broadcast, official support says the recording is moved into the Library within about 48 hours.
- Checked: 2026-11-27
- Status: checked against the official site (map, search, and a test scrape of the latest Shoud)
- Retrieved with: Firecrawl map, search, and scrape

This is an index of official URL patterns for looking up monthly webcasts and especially their transcripts. Prefer transcripts over parsing video. Use [[skills-drafts/crimson-circle-lookup]] when answering Crimson Circle questions from a Shoud. Look up the needed Shoud on demand with Firecrawl. Do not catalog or scrape the whole library.

## URL patterns

- Library index (all series, Adamus era and Tobias era): https://www.crimsoncircle.com/library
- Series page: https://www.crimsoncircle.com/library/{series-slug} — current series as of 2026-11-27: https://www.crimsoncircle.com/library/the-wizdom-series (The Wizdom Series, "October 2026 TO NOW"). A series page typically lists each Shoud as a card with number, title, date, a short official summary, and a link. Example confirmed 2026-11-28: [[sources/crimson-circle-walk-on-shoud-9]] on https://www.crimsoncircle.com/library/walk-on-the-powerless-life-series (11 Shouds, September 2015 – July 2016).
- Shoud / transcript page: https://www.crimsoncircle.com/library/{series-slug}/{shoud-slug}
  - Numbered current-series example: https://www.crimsoncircle.com/library/the-wizdom-series/the-wizdom-shoud-2
  - Older series sometimes use a title slug instead of `…-shoud-N`, for example https://www.crimsoncircle.com/library/masters-series/waves-of-consciousness
- Official English transcript PDF (linked from the Shoud page as "Transcript PDF"): `https://cdn.crimsoncircle.com/library/{id}/{id}/{id}/pdf/en-US/{YYYYMMDD}_{Series}_Shoud-{NN}_English.pdf`
  - Latest as of this check: https://cdn.crimsoncircle.com/library/55/354/1209/pdf/en-US/20261107_Wizdom-Series_Shoud-02_English.pdf
  - Translation PDFs use the same stem with a language folder and name (for example `/pdf/zh-CN/…_Chinese.pdf`)
- Live / upcoming webcast: https://www.crimsoncircle.com/events/monthly-webcast (official page title: "Monthly Webcast"; described as a free monthly webcast with Geoffrey and Linda Hoppe and Adamus Saint-Germain)
- Calendar and upcoming events: https://www.crimsoncircle.com/events/calendar, https://www.crimsoncircle.com/events/upcoming-events
- How-to articles (support): https://support.crimsoncircle.com/hc/en-us/sections/360012315272-Monthly-Shoud-and-Channel-Library

Site navigation labels include "Current Series" and "Latest Shoud." As of 2026-11-27 the current series was The Wizdom Series and the latest Shoud was number 2 (November 7, 2026). There was not a separate stable `/latest-shoud` path confirmed in this pass; start at the library or the current series page.

Search queries that work: `site:www.crimsoncircle.com/library {series or topic} Shoud`; `site:www.crimsoncircle.com/library the-wizdom-series`; `site:cdn.crimsoncircle.com/library pdf Shoud English {series or date}`.

## Free vs paywalled

- **Free, no login observed on 2026-11-27:** the Channel Library, series pages, individual Shoud pages (video/audio players, official summary, highlights, and the full English transcript on the page), official transcript PDFs on cdn.crimsoncircle.com, and the monthly webcast page (described as free). The library itself says these core messages are "delivered via free monthly webcasts" and calls the collection a "vast and free library."
- Official support notes that, in a browser, copy-paste of transcript text on the Shoud page may be blocked, and recommends downloading the PDF. Firecrawl's scrape of the November 7, 2026 Shoud still returned the full official transcript in markdown, and also the PDF URL. Prefer the on-page transcript or the official PDF; do not parse the video unless the transcript is missing.
- **Paid / not for unauthenticated scraping:** Cloud Classes and many store workshops. Those often sell time-limited access to recordings and text (the types-of-events page mentions 90-day access for some live events). Do not bypass a login or paywall. If a page requires an account, stop and record that in the source receipt.
- A site account may still be involved in some download or Angel-membership features; that was not required for the library transcript test in this pass.

## Test scrape (2026-11-27)

Latest monthly Shoud then on the library: *The Wizdom Series / 2 | Beyond Emotional Duality*, dated November 7, 2026. Page: https://www.crimsoncircle.com/library/the-wizdom-series/the-wizdom-shoud-2. Firecrawl retrieved the official summary, highlights, and full English transcript, plus the official English PDF link, with no login wall. Sample receipt: [[sources/crimson-circle-wizdom-shoud-2-beyond-emotional-duality]].

## Recheck when

- A new monthly Shoud is posted, the current series changes, or transcript access starts requiring a login.

## Used by

- [[skills-drafts/crimson-circle-lookup]]
- [[RULES]]
- [[traditions/crimson-circle]]
- [[sources/crimson-circle-wizdom-shoud-1-the-wisdom-pause]]
- [[sources/crimson-circle-wizdom-shoud-2-beyond-emotional-duality]]
- [[sources/crimson-circle-walk-on-shoud-9]]
- [[sources/crimson-circle-the-great-and-series]]
- [[notes/the-great-and-series]]
