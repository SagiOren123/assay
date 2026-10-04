**Recommendation: adopt Dramatiq for background jobs, and keep Celery for the SQS-based billing service**

We compared Dramatiq and Celery for background job processing. I recommend Dramatiq as our default going forward.

**Performance:** In our load test, Dramatiq processed 2,400 jobs/s versus 1,900 for Celery, about 26% higher throughput.

**Operational simplicity:** Celery needs a separate beat process to handle scheduling, which is one more component to deploy, monitor, and keep running.

**Trade-offs:**
- Dramatiq has no result backend by default. Jobs that need to return results will need us to enable one explicitly.
- Celery supports more brokers, including SQS. Dramatiq's broker support is narrower.

**Billing service:** The billing service is built on SQS, and Celery's broker support is the reason to leave it there. Migrating it would mean changing brokers for no clear gain, so it stays on Celery.

**Proposed next steps:**
1. Use Dramatiq for all new background job work.
2. Leave the billing service on Celery.
3. Add a result backend only for Dramatiq jobs that need one.
