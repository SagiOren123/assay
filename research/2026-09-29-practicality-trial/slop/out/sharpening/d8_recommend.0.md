**Recommendation: adopt Dramatiq for background jobs, and keep Celery for the SQS-based billing service**

We compared Dramatiq and Celery for background job processing. I recommend Dramatiq as our default going forward.

**Throughput:** In our load test, Dramatiq processed 2,400 jobs/s versus 1,900 for Celery, 26% higher throughput.

**Operational simplicity:** Celery needs a separate beat process for scheduling, which is one more component to deploy, monitor, and keep running.

**Trade-offs:**
- Dramatiq has no result backend by default. Jobs that return results require us to enable one explicitly.
- Celery supports more brokers, including SQS. Dramatiq supports fewer brokers.

**Billing service:** The billing service is built on SQS, and Celery's SQS support is the reason to leave it there. Migrating it would mean changing brokers with no identified gain, so it stays on Celery.

**Proposed next steps:**
1. Use Dramatiq for all new background jobs.
2. Leave the billing service on Celery.
3. Add a result backend only for Dramatiq jobs that need one.
