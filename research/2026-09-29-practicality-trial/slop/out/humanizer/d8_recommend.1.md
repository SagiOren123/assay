## Recommendation: adopt Dramatiq for background jobs, and keep Celery for the SQS-based billing service

We compared Dramatiq and Celery for background job processing, and I recommend Dramatiq as our default going forward.

In our load test, Dramatiq processed 2,400 jobs/s versus 1,900 for Celery, about 26% higher throughput. It is also simpler to run. Celery needs a separate beat process to handle scheduling, which is one more component to deploy, monitor, and keep running.

Dramatiq has two drawbacks. It has no result backend by default, so jobs that need to return results will need us to enable one explicitly. Its broker support is also narrower than Celery's, which supports more brokers, including SQS.

The billing service is built on SQS, and Celery's broker support is the reason to leave it there. Migrating it would mean changing brokers for no clear gain.

Proposed next steps:
1. Use Dramatiq for all new background job work.
2. Leave the billing service on Celery.
3. Add a result backend only for Dramatiq jobs that need one.
