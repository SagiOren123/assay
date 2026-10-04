# 47 Minutes of Nothing: A Search Outage Postmortem

On March 3, our search service returned empty results for 47 minutes. There were no errors and no crashes, just confident, empty responses.

## What happened

We had built a new search index and were ready to switch to it. A config change pointed the index alias at the new index. The index had finished building but not warming, so queries hit a cold index and came back with nothing.

CI passed the change because it only checks that config is syntactically valid. It can't tell whether the target index is ready to serve traffic.

Review passed it too, because I approved it myself. I assumed the alias switch waited for warm-up. It didn't. I never verified that, and nothing in our process required me to.

## How we found out

Monitoring didn't catch it. A customer support ticket did, 31 minutes in. About 12% of search traffic was affected, all of it from users on the EU cluster. Once someone identified the cause, rollback took 4 minutes.

## What we changed

**The alias switch now blocks until the index reports warm.** My assumption is now the actual behavior, enforced by the system instead of by a reviewer's memory.

**A synthetic search probe now alerts after 3 consecutive empty results.** We should have heard about this before a customer did.

## What we decided against

We seriously considered requiring two approvers for config changes and decided against it, because it wouldn't have caught this. A second reviewer would likely have made the same assumption I did, since the diff looked correct. The gap was in what our tooling verified, not in how many people looked at the change.

## What's still open

The probe runs every 60 seconds and alerts after three consecutive empty results, so worst-case detection is still around 3 minutes. That's a big improvement over 31, but we're not sure it's good enough. We could probe more often, alert on two failures, or accept the current tradeoff against false positives. We haven't settled it yet.

## The takeaway

If a review depends on "I assumed it would...", the system should be checking that instead. Make the assumption true by construction, and make sure you hear about failures before your customers do.