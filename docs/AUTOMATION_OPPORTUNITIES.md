# Automation opportunities (proposed only)

> Historical V1.0 notes retained below for traceability. See the V2.0 update at the end for current release details.

| Opportunity | Workflow | Integrations / requirements | Potential benefit | Complexity |
|---|---|---|---|---|
| Branch calendars | Confirm request → transactionally reserve bay → create branch event → reconcile changes | Backend, Google Calendar OAuth, one calendar per branch or resource, secure token store | Fewer manual calendar updates; visibility | Medium–high |
| Appointment reminders | Confirmed visit → scheduled job → opt-in SMS/email → delivery log | n8n or worker, SMS/email provider, consent, idempotent log and retry | Help customers remember visits | Medium |
| Quotation follow-up | Approved contact form → inquiry queue → assigned branch → follow-up after agreed interval | Backend/CRM, consent, staff permissions | More organized follow-up | Medium |
| Maintenance reminders | Customer consents → service completion → due-date rule → reminder | Service history DB, consent, unsubscribe, SMS | Encourage timely maintenance | Medium |
| Branch reporting | Aggregate confirmed/completed/cancelled counts per branch → scheduled digest | DB, reporting access, email/Sheets with approved sharing | Operational visibility | Medium |
| Parts availability | Record SKU/branch stock and reservations → threshold alert | Inventory system, real stock adjustments, permissions | Reduce manual stock checks | High |

Potential needs, not verified current problems. No external workflows are activated. Production requires data protection, opt-in communications, reliability, monitored retries, verified integrations, and staff agreement. No guaranteed results or time savings.

## V2.0 implementation
Admin Automation center provides local SMS/email channel toggles, configurable reminder hours and template, manual simulation check and deduplicated logs for confirmations, reminders, quotation notifications, eligible follow-ups and branch calendar sync. No provider configured, no messages/events created. Confirmed future visits only; awaiting approval unexpired quotations only; logs are past simulation snapshots. Reschedules produce distinct schedule keys; no actual queued jobs to cancel. Future production: secure API emits business events; n8n handles scheduled triggers, opt-in/opt-out, retries, idempotency keys, status and delivery reports. Separate Tagbilaran/Tinago calendars; backend DB is source of truth, calendar events secondary. Requires authorization and staff policy. Maintenance reminders and inventory alerts remain future production opportunities.

## V3.0 service desk
Automation module now explains triggers and exclusions before controls; separates configuration, sample message preview/manual simulation and logs. Reminders, quotations and separate calendar simulation retain existing local logic. Maintenance reminder concept explained but not executed as a scheduled process. No provider or live workflow connected.
