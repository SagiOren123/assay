**Incident Summary: Internal API Gateway Outage, 2026-09-12**

On 2026-09-12, the internal API gateway was down for 47 minutes because its TLS certificate expired. About 18% of requests failed during that window.

The certificate's auto-renewal cron had been disabled during a migration in August, so no renewal ran and nothing flagged the approaching expiry.

We fixed it by renewing the certificate and re-enabling the cron.

**Action item:** Add an alert that fires 14 days before any certificate expires, so a failed or disabled renewal is caught well before it causes an outage.
