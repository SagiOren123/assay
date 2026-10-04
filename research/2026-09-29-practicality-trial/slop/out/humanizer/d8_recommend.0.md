**Recommendation: adopt Dramatiq for background jobs, and keep Celery for the SQS-based billing service**

We compared Dramatiq and Celery for background job processing. I recommend Dramatiq as our default going forward.

In our load test, Dramatiq processed 2,400 jobs/s versus 1,900 for Celery, about 26% higher throughput. It is also simpler to run. Celery needs a separate beat process for scheduling, which is one more component to deploy, monitor, and keep running.

Dramatiq has two drawbacks. It has no result backend by default, so jobs that need to return results will need us to enable one explicitly. And its broker support is narrower than Celery's, which includes SQS.

That second point decides the billing service. It is built on SQS, and Celery's broker support is the reason to leave it there. Migrating would mean changing brokers for no clear gain.

Next steps:
1. Use Dramatiq for all new background job work.
2. Leave the billing service on Celery.
3. Add a result backend only for Dramatiq jobs that need one.
