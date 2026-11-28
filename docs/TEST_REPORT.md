# V3.0 test report — 2026-11-28

- `npm ci`, `npm run lint`, `npm test`, `npm run build`: passed locally. 39/39 Node tests: all 29 baseline tests (route harness expanded to 11 routes) plus 10 V3 checks.
- V3 tests: fact assets/reviewed replacement/archiving; active service links; quote prefill and escaping; branch metrics; deduplicated task queue; admin module retention; onboarding markup; automation explanatory UI; assessment filter.
- Template harness is not a rendered browser. Chromium launch and first navigation attempted, blocked by `net::ERR_BLOCKED_BY_ADMINISTRATOR` at local HTTP URL. Browser script expanded for 11 routes and V3 flows; no mobile/desktop screenshot, WCAG, end-to-end, Lighthouse or print/PDF verification.
- Static build and clean archive subpath/asset/retention checks recorded below after packaging. No live GitHub deployment.
- No production credentials or real data used.

Static homepage asset budget: default template references 15 distinct local image files totaling 634,376 bytes; HTML/CSS/JS files total 132,985 bytes; combined uncompressed file size 767,361 bytes (not a measured browser transfer). All V2 archive file paths retained. No full rendered verification.
Repository subpath HTTP check: passed (8 resources, status 200 and expected MIME, including experience module, reviewed card and thumbnail). Clean extraction test: npm ci, syntax, 39 tests, build and archive integrity verified against final source package.
