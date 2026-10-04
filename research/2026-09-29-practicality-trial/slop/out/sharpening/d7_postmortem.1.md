**Incident Summary: Internal API Gateway Outage, 2026-09-12**

On 2026-09-12, the internal API gateway was down for 47 minutes because its TLS certificate expired. About 18% of requests failed during that window.

The certificate's auto-renewal cron had been disabled during an August migration, so no renewal ran and no alert fired before the certificate expired.

We resolved the outage by renewing the certificate and re-enabling the cron.

**Action item:** Add an alert that fires 14 days before any certificate expires, so a failed or disabled renewal is caught with two weeks left to fix it.
