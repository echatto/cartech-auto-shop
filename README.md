# CarTech Auto Service — V3.0 Final Cumulative Release

Independent website concept for Tagbilaran and Tinago branches, based on the actual V2.0 final cumulative ZIP. Complete standalone static project. Not commissioned or endorsed; fictional data only. No external workflows, bookings or messages are sent.

## Quick start
Prerequisite: Node.js 20+ and npm. Extract into a new folder and open it in VS Code.

```bash
npm ci
npm run dev
```
Open http://127.0.0.1:4173/. Stop with Ctrl+C. No dependency downloads, API key or account needed.

```bash
npm run lint
npm test
npm run build
npm run preview
```
Stop dev before preview (same port). PowerShell alternate port: `$env:PORT=4174`. Build copies static files into `dist/`.

## Walkthrough for client presentation
1. Home: real supplied workshop photos, packages and brand logo crops. All poster prices are historical reference, not confirmed current offers.
2. Services: search/filter/details; Parts & brands: maintained catalog. Gallery: supplied workshop images and reviewed tips. Auto Facts: five reviewed educational notes; original poster with unsupported numeric claim retained in source but replaced in public view. Branches: call, Messenger, maps and Facebook.
3. Quotation: select branch, fictional vehicle/contact details, services/products and custom concerns. Submit locally. Staff demo opens the quotation, records assessment and line items, adds discount/charges, issues a revision, simulates acceptance and converts to appointment. Print / Save as PDF uses the browser's print dialog. No message or quote is sent.
4. Booking: select services or Other, enter fictional contact and vehicle details, select date/slot, save. Optional personal Google Calendar link is not a real shop booking.
5. Footer → Demo dashboard: daily overview, branch-filtered task queue, quick-start guide, appointments, branch calendar (agenda), quotes, customers/history, services/categories, parts/lubricants, brands, packages, branch settings, gallery, automation and backup. Modify service price or availability and return to catalog to see same-browser changes.
6. Automation: configure sample SMS/email and reminder window; run sample service desk check to generate local confirmation/reminder/quotation/calendar logs. Nothing is connected.
7. Backup: export/import fictional JSON; reset restores seed data. Reset is destructive to all local demo edits. Browser storage is scoped to origin, not a shared database. Export before resetting.

## Deployment to GitHub Pages
Verify owner permission for photos/logo, current prices and business facts before public publication. Noindex does not provide privacy. Static GitHub Pages is for the concept, not an operational booking backend; use an appropriate production host for live commercial services.

Create a repository such as `cartech-auto-service` or clone your existing repository. For a new repository:

```bash
git init
git add .
git commit -m "CarTech V3.0 final cumulative release"
git branch -M main
git remote add origin https://github.com/echatto/cartech-auto-service.git
git push -u origin main
```
For an existing repository, clone it, copy the V3 source into it without overwriting `.git`, review changes, commit and push. Do not force push. In GitHub Settings → Pages → Source → GitHub Actions, select the included workflow. After successful deployment, open `https://echatto.github.io/cartech-auto-service/` (example only). Hash routes such as `#quotation`, `#booking` and `#dashboard` work without a server rewrite. No repo created or published in this delivery.

## V3.0 changes
Concern-first homepage, dedicated `#facts` route, context-aware quotation links, live booking summary, grouped service desk navigation, daily metrics and actionable queue, eight-step Help checklist, and informative automation previews. All existing 13 modules remain available. `cartech-demo-v2` local data is preserved on the same origin; onboarding is stored separately. No official logo additions or live integrations.

## Structure and decisions
- `src/data.js`: original business facts, service definitions, scheduling helpers.
- `src/model.js`: catalog seeds, customer/quote validation, pricing, notification simulation and data enrichment.
- `src/store.js`: versioned local repository, backup validation, migration, booking/status/CSV logic.
- `src/modules.js`: reusable maintenance, quote, gallery, calendar and automation interfaces.
- `src/experience.js`: Auto Facts, concern paths, task derivation, overview and onboarding.
- `src/app.js`: original page shell and retained routes, extended page rendering/event handling.
- `src/style.css`: V1 responsive styles plus V2 workshop palette and V3 editorial and service desk layouts.
- `public/images/`: original V1 SVG assets, all 23 supplied photos as WebP, smaller variants, cropped CarTech/ZIC/Shell marks. Remaining six brands have text fallback and an upload field.
- `scripts/`: Node server/build; `.github/workflows/deploy.yml`: existing CI and Pages deploy.
- `tests/`: nine original Node tests, additional V2/V3 tests and optional browser QA.
- `docs/`: full register, release manifest, research, source/asset provenance, production and test documentation.

No framework rewrite or new npm dependency. Native JavaScript and CSS retained. localStorage is used instead of proposed IndexedDB to maintain a simple V1 migration; image uploads limited to 300 KB each, total storage is browser-quota limited. Backup import limited to 5 MB. Cross-tab storage events reload state but not transactional. Use only fictional details; public local dashboard is not authentication. Legacy V1 records migrate on load and persist on first save; original V1 key is retained, so same origin matters. Source data is not a production database. For an official website, implement secure shared API, staff auth, consent, privacy, asset storage, provider authorization and server-side conflict prevention.

## Tests
`npm test` includes 39 logic/template tests. `npm run lint` is JavaScript syntax checking, not full ESLint/TypeScript validation. Optional browser suite: `python -m pip install playwright`, `python -m playwright install chromium`, then `python tests/browser.py` while server runs. `CARTECH_URL` and `CHROMIUM_PATH` optional. Chromium policy prevented local navigation in this environment; no screenshots or rendered layout certification. See docs/TEST_REPORT.md and docs/IMPROVEMENT_REGISTER.md for full evidence and gaps.
