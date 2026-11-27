# Content export from the old Wix site

Crawled with Playwright from https://www.indigoluxuryresidence.com on 27 November 2026.

- `pages.json`: every visible heading, paragraph, list item, link, image (with its alt text) and iframe, per page, in page order, plus each page's title and meta description. Pages: `/`, `/residences-overview`, `/oak-classic-residency`, `/copy-of-oak-classic-residency` (which redirects to `/neptune-residency`), `/neptune-residency`, `/testimanials`, `/about-1`, `/book-now`.
- `image_alts.json`: the original Wix image IDs with the alt texts used on the old site.
- `images/`: the original full-size photos with their original file names (about 350 MB). These are kept locally only and are excluded from git and the zip. The optimised copies used by the site are in `assets/img/`.

Differences between this export and the brief are listed in `docs/OPEN_QUESTIONS.md`.
