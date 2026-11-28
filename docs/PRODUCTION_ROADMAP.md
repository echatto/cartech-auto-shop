# Production roadmap

> Historical V1.0 notes retained below for traceability. See the V2.0 update at the end for current release details.

1. Owner review: logo, permissioned photos, official branch names/maps/contact details, service matrix, prices or quote policy, opening hours and holidays. Approve official site and privacy wording before removing noindex.
2. Backend: REST API using Laravel or Node, relational PostgreSQL/MySQL, branch/service/resource/appointment tables, authenticated staff accounts with per-branch role controls. Server-side validation, database transactions and overlap prevention; idempotency keys on requests; audit trail and backups. Do not trust the static demo records or client permissions.
3. Booking: define actual bay capacity, durations, holidays, buffer periods and confirmation rules. Use API availability, server reservation transaction, separate Google calendars with OAuth, secure refresh tokens, cancellation/rescheduling, sync/reconciliation. Calendar link currently is for a personal event only.
4. Notifications: explicit consent, staff approved messages, encrypted secrets, provider webhook verification, delivery logs, retries and opt-out. n8n workflows can be implemented after owner approval; none are running.
5. Optional payments: require owner-approved pricing/deposit policy, hosted Xendit checkout, server-created sessions and verified webhooks; never collect card data on this concept. Not needed for V1.
6. Host on appropriate production hosting with TLS, least privilege, backups, monitoring, security patches, data retention/deletion and privacy review. Implement accessibility and browser testing, analytics only with appropriate consent. Production indexing, canonical URLs, business schema and sitemap only with approval. GitHub Pages cannot run a private backend.

## V2.0 production prerequisites
Keep static demo separate from real operation. Laravel REST API + MySQL are suggested (not installed); server-enforced staff roles/branch permissions, secure sessions, encrypted transport, protected customer data and retention controls; transactional booking/capacity and quote revisions; upload validation/private object storage; consent and audit. Integrate authorized Google Calendar OAuth per branch, n8n workflow for SMS/email/maintenance and provider credentials only server-side. No real payment until authorized and reconciliation/security implemented. Owner approves prices, branding, asset rights and contact details. Actual branch bay capacity, holidays, technician/equipment availability and service duration must be verified.

## V3.0 carry-forward
No production infrastructure added. New staff action queue and onboarding are local, not secure permissions or staff training certification. Official logo assets, owner-approved prices/permissions, actual availability, full browser QA and production integrations remain outstanding.
