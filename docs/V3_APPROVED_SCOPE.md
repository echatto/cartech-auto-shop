# CarTech Auto Service — Consolidated V3.0 improvement register

Review date: 2026-11-28. Baseline: V2.0 final cumulative ZIP. V3.0 approval: granted 2026-11-28; historical planning snapshot. See IMPROVEMENT_REGISTER.md for release statuses. This planning document does not modify or replace the V2.0 application. All 82 previously approved requirements and historical implementation/testing statuses are retained; two distinct new requirements are proposed. The V3.0 delta below supersedes only affected priorities and adds acceptance criteria to (not removes criteria from) the baseline. All other baseline rows remain unchanged. P0* production prerequisites remain conditional.

## V3.0 delta

| ID | V2 priority | V3 priority | Scope | Benefit | Complexity | Additional acceptance criteria |
|---|---|---|---|---|---|---|
| CT-008 | P1 | P1 | Homepage conversion redesign | Stronger first impression and appointment intent | Medium | Photo-led hero names both locations and core services; one primary appointment CTA and secondary quote CTA; real contact option visible; mobile and desktop checked. |
| CT-009 / CT-011 / CT-012 | P1 / P2 / P1 | Unchanged | Art direction, typography and layout | Trust and readability | Medium | Use supplied photos and consistent brand colors; varied sections, readable line lengths, restrained decoration; no invented claims or logos. |
| CT-017 | P2 | P1 | Auto Facts editorial experience | Education and relevant service inquiries | Medium | All five supplied Auto Facts reviewed, accessible as text and images in a dedicated section, with relevant service/booking links; 2–3 featured on homepage; unverified claims omitted or corrected, with sources recorded; original images retained for approved use only. |
| CT-018 / CT-022 | P1 / P2 | Unchanged | Customer-oriented service explanations and FAQs | Reduces uncertainty | Medium | Explain common concerns, service purpose, quote/inspection requirements and next steps; no unverified offers, guarantees or diagnoses. |
| CT-019 / CT-020 / CT-021 | P1 | P1 | Branch and quote conversion | Allows customers to choose contact or quote instead of immediate booking | Medium | Two branch contacts, directions, quotation and booking links remain available; selected branch/service carried forward where relevant; owner-dependent details clearly labeled. |
| CT-043 | P2 | P1 | Booking review and confirmation clarity | Fewer incomplete or mistaken requests | Medium | Summary shows branch, services, vehicle, preferred date/time, contact, estimate status and next action; editable before submit; demo reference is not a confirmed appointment. |
| CT-044 | P1 | P1 | Task-oriented staff navigation | Faster daily operations | Medium | Daily operations, catalog maintenance, automation, settings and backup grouped; all 13 V2 modules reachable; clear active state and contextual actions. |
| CT-048 | P2 | P1 | Actionable dashboard metrics | Staff understand workload quickly | Medium | Today’s appointments, outstanding requests, quotations awaiting assessment and upcoming visits derived from actual filtered local records; each metric links to matching list. |
| CT-045 / CT-047 / CT-049 / CT-050 | P1 / P1 / P2 / P1 | Unchanged | Staff appointment and quotation workspaces | Fewer steps and less duplicated entry | Medium | Search, filters, calendar, assessment, quote revisions, print/PDF and conversion preserved; clear next permitted action and status definitions. |
| CT-052 / CT-053 / CT-054 | P1 | P1 | Simplified public navigation and mobile booking | More usable customer journeys | Medium | Prominent appointment and quote links; no obscured controls at 375px; branch and service context persists; no extra modal or carousel dependency. |
| CT-055 / CT-056 | P1 | P1 | Accessible public and staff UI | Usability for keyboard and mobile users | Medium | Keyboard navigation, meaningful focus, labels, status announcements, readable contrast and touch targets checked; no certification without audit. |
| CT-057 | P2 | P1 | Form usability and state preservation | Less re-entry and frustration | Medium | Fields and focus survive filter/slot changes; actionable field errors; no accidental submission; draft retention where appropriate without collecting real data. |
| CT-058 | P2 | P1 | Compact responsive service desk | Easier staff use on phones and tablets | Medium | Daily actions visible without unnecessary columns; details progressively disclosed; all modules remain usable at four reference widths. |
| CT-059 / CT-060 / CT-064 | P1 / P2 / P1 | Unchanged | Homepage performance, metadata and shared data | Faster and consistent customer experience | Medium | Optimize hero and Auto Facts images; no autoplay or unnecessary requests; target initial transfer below 1 MB, measure when browser available; branch/service content derives from shared data; keep noindex. |
| CT-075 | P1 | P1 | Informative automation center | Staff understand what will happen and why | Medium | Plain-language trigger/channel/status explanations; configuration and manual simulation separated; sample logs and exclusions visible; clear Not connected label; zero real messages/events. |
| CT-002 / CT-066 / CT-067 | P0 / P0 / P1 | Unchanged | Regression, visual QA and deployment | Reliable client demonstration | High | Rerun 29 baseline tests plus new tests; check 375/768/1024/1440px, complete booking/quote/admin journeys and subpath assets; report any blocked tests honestly. |
| CT-083 | New | P1 | New-staff onboarding and contextual help | Reduces training burden | Medium | First-use quick guide and persistent Help explain requests, quotes, confirmations, calendar, status labels, demo mode and reset; fictional walkthrough; dismiss/reopen without losing work. |
| CT-084 | New | P1 | Unified service desk action queue | Helps staff prioritize outstanding work | Medium–High | Branch-filtered queue for pending appointments, quotes awaiting assessment and actionable follow-ups with clear next steps; source records remain authoritative; actions open existing modules; no duplicates or separate shadow records. |

Historical planned delta; approved for V3.0. See the release register for implementation and QA evidence. Static demo compatible; real shared records, production analytics, secure staff roles, live integrations and concurrent booking validation require separate authorized production infrastructure.

## Dependencies and conflicts
- Auto Facts reuse gallery assets; editorial review precedes public display. Keep originals, but suppress misleading claims in public content.
- Homepage uses shared catalog and branch data. Booking and quotation remain separate actions; prefill context, do not auto-confirm or collect real personal details.
- Staff task queue and metrics derive from appointments and quotations; no duplicate records, no new authentication claims. Group navigation instead of deleting existing modules.
- Automation is a simulation; keep live calendar/SMS/email and production privacy/authentication/API deferred unless separately authorized.
- Preserve V2 data format or add tested migration; retain all original routes and functionality. Re-run baseline tests, then browser/mobile and task-based tests where available. No fabricated screenshots or claims of conversion gains.
- Owner confirmation and supplier permissions, six missing logos, current pricing, branch capacity, accessible browser verification and other V2 partial/deferred items remain outstanding.

## Priority summary
84 IDs: 7 unconditional P0, 3 conditional P0*, 52 P1, 11 P2, 11 P3. Five existing P2 items promoted to P1 (CT-017, CT-043, CT-048, CT-057, CT-058); CT-083 and CT-084 added as P1.

---

## Preserved V2.0 baseline register (historical status, not V3 implementation)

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
