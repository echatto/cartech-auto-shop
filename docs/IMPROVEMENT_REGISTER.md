# V3.0 consolidated improvement register — release status

Approved 2026-11-28. Actual V2 ZIP used as baseline. All CT-001–084 accounted for. The historical V2 matrix follows unchanged for traceability; the V3 table below supersedes affected statuses/priorities. Unchanged baseline requirements retain their implementation status; the 29 baseline tests were rerun. Full original acceptance criteria and approved delta are in V3_APPROVED_SCOPE.md. No live production integrations authorized.

| IDs | V3 priority | Status | V3 evidence / acceptance notes |
|---|---|---|---|
| CT-008, 009, 011, 012 | P1/P1/P2/P1 | Implemented CSS/templates; visual QA blocked | Photo-led editorial homepage, varied sections, concern-first paths and revised hierarchy. No rendered verification. |
| CT-017 | P1 (upgraded) | Implemented / editorial review | Five facts with references, three featured, original unsupported 10% poster retained but replaced in public gallery and facts by corrected artwork. Admin archive controls visibility; no separate article editor. |
| CT-018, 022 | P1/P2 | Implemented / partial | Concern-based pathways and inspection guidance; existing FAQs retained, no owner-specific new policies invented. |
| CT-019, 020, 021 | P1 | Implemented templates/logic | Both branch contacts preserved, direct booking links, service/branch quote preselection. Owner accuracy remains outstanding. |
| CT-043 | P1 (upgraded) | Improved / partial | Live contact/vehicle summary and next-step guidance, reference retained; no separate mandatory review step. |
| CT-044 | P1 | Implemented template | All 13 old modules plus overview and help grouped with active state. |
| CT-045, 047, 049, 050 | P1/P1/P2/P1 | Retained and improved | Existing appointment/quote workflows, calendar, filters and CSV retained; guidance and contextual tasks. Browser print/PDF still unverified. |
| CT-048 | P1 (upgraded) | Implemented logic/template | Four live derived metrics; filter links open today, pending, assessment or calendar workspace. |
| CT-052, 053, 054 | P1 | Implemented CSS/template; browser blocked | Auto Facts navigation, contact/quote/booking links, mobile nav, no customer action bar inside admin. |
| CT-055, 056 | P1 | Partial | Focus styles, semantic labels, pressed states, reduced motion. Keyboard, actual contrast and touch-target audit blocked. |
| CT-057 | P1 (upgraded) | Improved / partial | Quote field drafts held in memory, booking live summary and focus retention after date/service changes. File input not retained after route changes; no full browser verification. |
| CT-058 | P1 (upgraded) | Implemented CSS; browser blocked | Responsive grouped nav, compact metrics/task queue and progressive module views. |
| CT-059, 060, 064 | P1/P2/P1 | Improved / partial | Thumbnail variants, lazy loading, noindex retained, branch names/catalog dynamic. Browser transfer/Lighthouse not measured; static metadata unchanged. |
| CT-075 | P1 | Implemented simulation UI | Trigger explanations, disconnected status, config, sample template preview and simulation history. Existing simulation tests pass; no live sends. Preventive maintenance still future. |
| CT-083 | P1 new | Implemented template and local checklist | Eight-step guide, status definitions, fictional scenario, reset and return; progress stored in separate local key. Browser persistence test supplied but blocked. |
| CT-084 | P1 new | Implemented logic/template | Branch-filtered derived appointment/quote queue; excludes converted/closed records; buttons open source records. No duplicate task storage. |
| CT-002, 066, 067 | P0/P0/P1 | Logic verified; browser blocked | 39 Node tests, 11 templates, clean build/subpath checks. Chromium policy blocks visual/interaction QA; GitHub live deploy not performed. |
| CT-003, 004, 010, 016, 023, 039 | carried forward | Owner-dependent / partial | Prior logo, usage rights, business facts, poster pricing, testimonials and actual capacity remain unverified. No invented logo/testimonial. |
| CT-005, 006, 061, 072–074, 076–082 | carried forward | Deferred | No backend, real customer data, authorized workflows or official publication. |

Priority totals follow the approved planning matrix (10 P0, 52 P1, 11 P2, 11 P3; P0* conditional). Individual IDs and original priorities are preserved below. These are planning priority totals, not counts of completed features.

## Historical V2.0 register (baseline evidence, not V3 test claims)

# Consolidated improvement register — V2.0 final

All CT-001–CT-082 IDs retained from approved review. Approval: user approved consolidated register. P0* denotes conditional production prerequisite. Implementation status describes static demo only; testing column distinguishes logic, source/template inspection, blocked browser and deferred live work. No live integrations authorized.

| ID | Priority | Approved requirement | Implementation status | Testing status | Acceptance criteria / completion notes |
|---|---|---|---|---|---|
| CT-001 | P1 | Two branches | Implemented | Core + render | Both original branches and direct links retained. |
| CT-002 | P0 | Browser and responsive QA | Blocked | Playwright navigation blocked | Run 10 routes at 4 widths and full UI flows locally; no screenshots claimed. |
| CT-003 | P1 | Confirm business facts | Partial | Source review | Original public-listed contacts kept; owner confirmation remains necessary. |
| CT-004 | P1 | Authentic photos/brand | Partial | Asset existence | 23 supplied images and logo crop included; owner and supplier permissions pending. |
| CT-005 | P3 | Live branch calendars | Deferred production | Not run | Separate authorized calendars, API sync and server conflict checks require backend. |
| CT-006 | P3 | Live appointment and quotation automation | Deferred production | Simulation tested | Approved SMS/email, consent, idempotence, retry and delivery monitoring require backend. |
| CT-007 | P3 | Framework migration | Deferred by design | Native JS regression | No unnecessary rewrite or dependencies; migration not needed for demo. |
| CT-008 | P1 | Photo-based homepage | Implemented | Render + assets | Workshop hero and genuine supplied photos replace illustrative hero. |
| CT-009 | P1 | Black/yellow/red/white branding | Implemented | Source review | Palette and poster logo added; rendered contrast still needs browser review. |
| CT-010 | P1 | Official supplier logos | Partial | Asset existence + logo upload code | ZIC and Shell logo crops from supplied posters; six text fallbacks. Approved originals and permission pending; external downloads failed. |
| CT-011 | P2 | Typography/spacing | Implemented | Source review | Responsive type and spacing refined; system fonts retained to avoid downloads. |
| CT-012 | P1 | Reduce repetitive layouts | Implemented | Render/source review | Photo hero, alternating workshop block, packages, restrained labels. |
| CT-013 | P2 | Interaction states | Partial | Source review | Focus, empty, validation, success, disabled states; loading indicators not comprehensive (local sync operations). |
| CT-014 | P1 | Categorized gallery | Implemented | Render/assets | 23 images, filters and dialog; visual and keyboard tests blocked. |
| CT-015 | P2 | Throttle before/after | Implemented | Render/assets | Side-by-side actual supplied images. |
| CT-016 | P1 | Oil-change packages | Implemented demo | Render + data | 3 reference posters, vehicle tiers and oil specs; current pricing unverified. |
| CT-017 | P2 | Maintenance tips | Partial | Render/assets | Five graphics included plus cautious air/fuel filter notes; no endorsement of unverified 10% claim or comprehensive fact-check. |
| CT-018 | P1 | Business-specific service copy | Implemented | Core/render | Original 8 tailored services, details and price methods; owner confirms offerings. |
| CT-019 | P1 | Branch-specific call/Messenger | Implemented | Render | Original contact links and branch cards; actual channels not contacted. |
| CT-020 | P1 | Branch profiles | Partial | Render | Separate address/hours/contact/directions; exact photo branch attribution not verified, gallery remains general. |
| CT-021 | P1 | Standalone quotation request | Implemented demo | Logic/render | Branch, vehicle, contact, services/parts, custom concerns, optional image, reference saved locally. |
| CT-022 | P2 | FAQ and introduction | Partial | Render | Original FAQ retained, workshop intro added; additional policy specifics await owner. |
| CT-023 | P2 | Owner-approved reviews | Deferred owner | Not run | No fake testimonials; add genuine approved feedback later. |
| CT-024 | P1 | Service/category maintenance | Implemented demo | CRUD test + render | Add/edit/archive/restore; public and booking use shared catalog; no shared database. |
| CT-025 | P1 | Brand maintenance | Implemented demo | Rename test + render | Name/category, image upload, archive, brand references; approved logos outstanding. |
| CT-026 | P1 | Parts maintenance | Implemented demo | Template + schema | Name, brand, category, SKU, fitment, sample availability, pricing. |
| CT-027 | P1 | Lubricant maintenance | Implemented demo | Template + schema | Viscosity, spec, volume, brand, price supported. |
| CT-028 | P1 | Pricing + quotation snapshots | Implemented demo | Logic tests | Fixed, starting, range, inspection, package/quote pricing; snapshots preserved. |
| CT-029 | P1 | Package maintenance | Implemented demo | Template + asset test | Edit inclusions, oil spec, tier prices, expiry, branch, archive. Reference only. |
| CT-030 | P1 | Branch-specific offerings | Implemented demo | Service restriction test + template | Services respect branch for booking; parts/packages have branch filter, quote selection disables unavailable catalog choices. Real stock/offerings unverified. |
| CT-031 | P2 | Gallery maintenance | Implemented demo | Template + schema | Local packaged image or limited upload, caption/category/archive and numeric display order. |
| CT-032 | P1 | Persistence, backup, migration | Implemented demo | Round trip + migration | Versioned localStorage, validated JSON backup/import, V1 IDs retained. Not IndexedDB; quota limited. |
| CT-033 | P1 | Archive vs deletion | Implemented demo | Restriction/rename test | Catalog archive/restore, historical appointment and quote snapshots; V1 appointment delete retained. |
| CT-034 | P1 | Custom concerns | Implemented demo | Logic tests | Other requires description; initial inspection 60 min; quotation supports free text. |
| CT-035 | P1 | Custom vehicle info | Implemented demo | Logic tests | Custom vehicle type/make/model/year/mileage retained; optional year. |
| CT-036 | P1 | Customer contact fields | Implemented demo | Logic tests | Fictional name and phone format, email and contact preference. |
| CT-037 | P1 | Multiple requested services | Partial | Duration test | Combined service duration and labels; fixed-price items total as samples, unknown prices require quotation. |
| CT-038 | P1 | Staff assessment and confirmation | Implemented demo | Quote transitions + core | Requested/under review/confirmed and assessment workflow, no live approval. |
| CT-039 | P1 | Branch capacity/calendars | Implemented demo | Capacity/closure tests | Hours, weekdays, closed dates, breaks, capacity and overlap checks. |
| CT-040 | P1 | Reschedule history | Implemented demo | Logic tests | Retains ID, creation and prior non-cancelled status; logs reschedule. |
| CT-041 | P0 | Invalid date/input | Implemented | Logic tests | Impossible dates, invalid slot, service, contact and branch rejected. |
| CT-042 | P1 | Duplicate appointments | Partial | Logic tests | Same local customer/slot duplicate blocked; storage event refresh, no atomic cross-tab protection. |
| CT-043 | P2 | Booking summary | Partial | Render | Summary includes customer/contact, sample fixed-item estimate, reference, personal calendar link; detail in admin. |
| CT-044 | P1 | Separate admin modules | Implemented demo | Template checks | Module navigation with dedicated appointments, quotes, maintenance, calendar, automation; not a secure login. |
| CT-045 | P1 | Calendar view | Implemented demo | Template check | Branch, status, start date and day/week/30-day agenda views; not graphical month grid. |
| CT-046 | P1 | Customer/vehicle/quote history | Implemented demo | Template check | Grouped by sample name/phone, vehicles and related records; not standalone customer CRUD. |
| CT-047 | P1 | Request and appointment details | Implemented demo | Logic/source | Details dialog, concerns, contact, assessment, status history. |
| CT-048 | P2 | Dashboard metrics | Implemented demo | Source/render | Appointment metrics reflect branch/status/search/date filters. |
| CT-049 | P2 | Search and reports | Implemented demo | Filter logic | Appointment and quote branch/status/date/search, CSV export. |
| CT-050 | P1 | Quote assessment, revision, print/PDF, conversion | Implemented demo | Logic tests + template | Itemized quantities/prices/discount/extra, validity, revision history, accept/decline, one-time conversion; print-to-PDF uses browser dialog not generated PDF file; browser unverified. |
| CT-051 | P2 | Activity and revision history | Partial | Logic tests | Appointment and quote status/revision history; catalog edit audit not implemented, local logs not tamper-proof. |
| CT-052 | P1 | Navigation | Implemented | Template/source | Public routes, footer tools and mobile nav; actual touch verification blocked. |
| CT-053 | P1 | Sticky mobile CTA | Implemented | Source | Call/message, quote, booking fixed mobile bar; visual test pending. |
| CT-054 | P1 | Narrow layout | Implemented CSS | Source | Single-column mobile service cards and responsive forms; actual viewport QA blocked. |
| CT-055 | P1 | Keyboard and dialog behavior | Partial | Source | Native dialog, labels, focus visibility and named navigation; complete keyboard/focus audit blocked. |
| CT-056 | P1 | Accessibility contrast/targets | Partial | Source | Contrast improvements, labeled forms and alt text; WCAG AA conformance not certified. |
| CT-057 | P2 | Form focus and rendering | Partial | Source | Text edits captured before slot rerender; no full mobile keyboard tests. |
| CT-058 | P2 | Responsive admin | Implemented CSS | Source | Wrapping navigation, scrollable tables, adaptive forms; visual QA pending. |
| CT-059 | P1 | Image optimization | Partial | Asset existence | 23 WebP, smaller home versions and lazy loading; actual network/Lighthouse budget not measured. |
| CT-060 | P2 | SEO/social metadata | Partial | Source | Meta title/description/noindex, relative OG image; social crawler may require absolute approved URL. |
| CT-061 | P3 | Production local SEO | Deferred owner | Not run | Indexing, canonical, structured data and sitemap after authorization. |
| CT-062 | P2 | Refactor code | Implemented | Syntax/tests | New model and modules split from V1 app; app still contains shared routing/events/templates. |
| CT-063 | P0 | Stored data validation/migration | Implemented | Logic tests | Schema checks, malformed fallback, V1 enrichment and backup import checks; not exhaustive security audit. |
| CT-064 | P1 | Central data config | Partial | Render and logic | Shared services/products/brands/pricing/branch fields, dynamic service count; original static FAQ/hero branch text retained. |
| CT-065 | P1 | Image MIME handling | Implemented | HTTP checks | JPEG, PNG, SVG, WebP supported in preview server. |
| CT-066 | P0 | Regression tests | Implemented logic / blocked browser | 29/29 Node tests | All nine original tests preserved; V2 logic/templates covered; actual browser blocked. |
| CT-067 | P1 | GitHub Pages subpath | Implemented static config | HTTP/build | Relative assets, hash routing, workflow retained; live deploy untested. |
| CT-068 | P2 | Docs and CI | Implemented | File check | README, changelog, docs, manifest, CI syntax/test/build. |
| CT-069 | P0 | Demo privacy | Implemented boundaries | Source | Fictional data notices, no submission network; public client can type arbitrary data, cannot enforce fictional identity. |
| CT-070 | P0 | Validate and escape input | Implemented safeguards | Logic tests/source | Escape templates, validate dates/prices/storage and approved image formats; no formal security audit. |
| CT-071 | P0 | Transparent simulation | Implemented | Source/render | Independent concept, local requests, sample prices, not secure admin or live delivery. |
| CT-072 | P0* | Production auth | Deferred production | Not run | Real auth, branch scoped permissions, protected sessions mandatory before real operations. |
| CT-073 | P0* | Production booking/quote API and DB | Deferred production | Not run | Shared transactional booking, quote/customer API and concurrent conflict checks require backend. |
| CT-074 | P0* | Production privacy controls | Deferred production | Not run | Owner privacy notice, retention, protected exports, access controls and deletion policies. |
| CT-075 | P1 | Interactive service desk automation | Implemented demo | Logic tests | Configurable SMS/email, template and timing, manual simulation confirmation/reminders/quotation/follow-up/calendar logs; no actual scheduled execution. |
| CT-076 | P3 | Live maintenance reminders | Deferred production | Not run | Owner maintenance policy, consent, scheduled delivery; future roadmap. |
| CT-077 | P3 | Live inventory and alerts | Deferred production | Not run | Stock movements and reorder workflow require shared DB. |
| CT-078 | P3 | Live quotation follow-ups | Deferred production | Simulation tested | Only awaiting approval and unexpired simulated; actual consent/provider required. |
| CT-079 | P3 | Digital job cards | Deferred future | Not run | Staff inspection/work tracking beyond current concept scope. |
| CT-080 | P3 | AI inquiry assistant | Deferred future | Not run | Approved knowledge, evaluation and escalation required. |
| CT-081 | P3 | Automated management reports | Deferred production | Not run | Local CSV available, real reports/delivery require integration. |
| CT-082 | P3 | Online payments | Deferred production | Not run | Authorized secure checkout and backend reconciliation; no payments collected. |

## Consolidated dependencies
Shared catalog → public pages and booking/quotation; pricing → historical snapshots; branch settings → capacity and calendars; customer fields → quotation/appointment/history; accepted quote → booking conversion; confirmed appointment or awaiting quotation → simulation logs. No duplicate IDs introduced.

Priority upgrades preserved: CT-050 and CT-075 are P1. Live SMS/calendar/auth/API remain deferred; no real customer data should be entered.
