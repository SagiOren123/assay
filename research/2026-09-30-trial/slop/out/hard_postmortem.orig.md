# 47 Minutes of Nothing: A Search Outage Postmortem

On March 3, our search service returned empty results for 47 minutes. No errors, no crashes, just polite, confident emptiness.

## What happened

We had built a new search index and were ready to switch to it. A config change pointed the index alias at the new index. The index had finished building, but it hadn't finished warming. Queries hit a cold index and came back with nothing.

The change sailed through CI, because CI only checks that config is syntactically valid. It has no idea whether the target index is ready to serve traffic.

It also sailed through review. I approved it myself, assuming the alias switch waited for warm-up. It didn't. I never verified the assumption, and nothing in the process forced me to.

## How we found out

Not from monitoring. Thirty-one minutes in, a customer support ticket told us something was wrong. About 12% of search traffic was affected, all of it users on the EU cluster. Once someone identified the cause, rollback took 4 minutes.

## What we changed

**The alias switch now blocks until the index reports warm.** The assumption I made is now the actual behavior, enforced by the system instead of by a reviewer's memory.

**A synthetic search probe now alerts after 3 consecutive empty results.** We should have been the first to know, not a customer.

## What we decided against

We seriously considered requiring two approvers for config changes. We decided against it because it wouldn't have caught this. A second reviewer would likely have made the same assumption I did, since the diff looked correct. The gap was in what our tooling verified, not in how many people looked at the change.

## What's still open

The probe runs every 60 seconds and alerts after three consecutive empty results, so worst-case detection is still around 3 minutes. That's a big improvement over 31, but we're not sure it's good enough. Do we probe more often, alert on two failures, or accept the tradeoff against false positives? We haven't settled it yet.

## The takeaway

When a review depends on "I assumed it would...", that's a sign the system should be checking instead. Make the assumption true by construction, and make sure you hear about failures before your customers do.