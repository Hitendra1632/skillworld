# Technical SEO (SIMULATED; no robots.txt, sitemap or CWV data fetched)

Checks to run and the likely state:
- robots.txt: confirm staging rules from the migration did not remain (e.g. Disallow: /). Likely culprit if indexing dropped sitewide.
- Noindex: look for a theme-level noindex meta on collection pagination.
- Canonicals: variant URLs (?variant=) must canonical to the product URL.
- Redirects: avoid chains; one hop only.
- Core Web Vitals: hero images unoptimised is typical after theme change; target LCP under 2.5s. Measure with PageSpeed/CrUX.
- Mobile and HTTPS: confirm viewport tag and no mixed content.
- Crawl depth: products within 3 clicks of home.
Skill note: seo-technical points to a bundled helper script; not run (not allowed, no network).
