# RUN-NOTES: seo-site-audit
All 5 steps ran against a fictional site description; every live-data finding is simulated.

Handoffs: all fine, but only in a text sense.
Issues:
- seo-technical and seo-sitemap rely on `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo ...` helper scripts that exist only in the original plugin, not in the installed skill folder. Recommend an autopilot note: "If helper scripts are unavailable, check by fetching /robots.txt and /sitemap.xml directly".
- seo-audit and seo-technical overlap heavily on crawl/indexing. Recommend step 2 prompt: "Cover only what audit.md did not: speed, rendering, security headers".
- seo-content-brief step 3 works from audit.md but the skill wants a keyword per brief; audit.md has none. Recommend step 1 prompt add: "list target keyword for each priority page".
- Missing optional inputs: Search Console access, goal. Recommend autopilot.json inputs: `search_console_data` (optional, paste), `goal`.
- Autopilot should state live data needs web access; without it outputs are hypotheses. Add a "no web access" fallback line.
