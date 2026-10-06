# Queueing theory for agent workflows

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

## Question

What do Little's law, Erlang, Kingman, Amdahl, Gunther's USL, and Reinertsen's flow principles say about running N parallel AI agents/subagents that feed a human review step? Where is the bottleneck, what fan-out is optimal, how do rate limits and batch size behave?

## Method

- Fetched primary PDFs into `sources/` (see `sources/INDEX.md`): Little 2011 (OR 59(3)), Gunther 2008 USL (arXiv:0808.1431). Kingman 1961: publisher landing page only (paywalled, metadata verified). Little 1961: doi.org 403 on direct, browser-UA, Wayback. Amdahl 1967: 2 URLs + Wayback failed.
- Formulas not readable in primary form taken from Wikipedia ([S]) or written from memory ([U]).
- Web search unavailable this run (session limit); Reinertsen 2009 and Erlang 1909/1917 not fetched.
- Arithmetic checked with a Python one-liner (M/M/1, M/M/2 Erlang C, USL, Amdahl).
- Tags: [P] read in primary source in `sources/`; [S] secondary source in `sources/`; [U] from memory, unverified.

## Verdict

- **Human review is the single server. Its utilization ρ sets everything.** Wait grows as ρ/(1−ρ): 20 min at ρ=0.5, 80 at 0.8, 180 at 0.9, 380 at 0.95 (worked example below). Adding agents raises λ, not reviewer capacity.
- **Cap fan-out so reviewer ρ ≈ 0.7–0.8**, not to "max agents". With 20-min reviews and 2 h per agent-PR, that is ~5 agents. At 6 the queue grows without bound.
- **Parallelism gains are capped twice.** Amdahl: serial human fraction σ caps speedup at 1/σ. USL: pairwise coordination cost κ makes throughput *fall* past p\* = √((1−σ)/κ).
- **Cheapest levers, in order:** shrink and standardize PRs (cuts review time τ and its variance c_s²), smooth arrivals (no synchronized fan-out bursts, lower c_a²), limit WIP. A second reviewer comes after those (ρ 0.9 → 0.45 cuts wait 180 → 5 min).

## Comparison

| Law | Statement | Assumptions | Agent-workflow reading | Tag |
|---|---|---|---|---|
| Little (1961/2011) | L = λW | Long-run limits of λ, W exist and are finite. Any discipline, no stationarity needed (sample-path version) | Open PRs = PR rate × time-to-merge. Measure 2, get the 3rd | [P] |
| Erlang B/C (1917) | M/M/c blocking (B) / wait probability (C) | Poisson arrivals, exp service, c servers | Concurrency-limited API slots or a reviewer pool as c servers | [S] |
| Kingman (1961) | E[Wq] ≈ (ρ/(1−ρ))·((c_a²+c_s²)/2)·τ | G/G/1, heavy traffic (ρ→1) | Wait = utilization × variability × review time. All three are levers | [S] title/structure; formula [S] |
| Amdahl (1967) | S = p/(1+σ(p−1)) → 1/σ | Fixed work, serial fraction σ | Human spec + review per task is σ | [P] via Gunther's restatement; Amdahl original unread |
| Gunther USL (2008) | C = p/(1+σ(p−1)+κp(p−1)), peak p\*=√((1−σ)/κ) | Fitted σ (contention), κ (coherency) | κ = merge conflicts, shared-context sync between agents. Retrograde past p\* | [P] |
| Reinertsen (2009) | Cost of delay, WIP limits, small batches | Economic framing of queues | Price the delay of waiting PRs, cap WIP, ship small | [U] |

## Body

### Little's law: L = λW

- Statement: average number in system = arrival rate × average time in system. [P] Little 2011 §1/§3.1 (`sources/Littles-Law-50-Years-Later.pdf`)
- Sample-path version: if the limits λ and W exist and are finite, L exists and L = λW. [P] Little 2011 §3.1
- Holds "under remarkably general conditions": for single queues and networks, for subclasses of items, and regardless of queue discipline. Finite-interval version needs no stationarity. [P] Little 2011 §2.1.4, §3.1.2
- Main practical use: know 2 of {L, λ, W}, compute the 3rd. [P] Little 2011 §2.3
- OM form (Hopp & Spearman): TH = WIP/CT. To raise output you need more WIP or shorter cycle time "unless some change is made in the … process itself." [P] Little 2011 §4.2.1–4.2.2
- Caveat from the law itself: LL "will not tell the managers how to handle trade-offs". It is a necessary relation, not an optimizer. [P] Little 2011 §2.3
- Overload feedback: in an Intel server benchmark, latency hits "a brick wall" near 18 req/s. Large queues *slow service* (μ falls as L rises), which hastens collapse. "Not like an ordinary M/M/1 queue." [P] Little 2011 §4.1.1. Human analogue: a reviewer facing 20 open PRs context-switches and slows down. [U, inference]
- ED staffing case: minimum servers = λ/productivity. Add 10–20% headroom because waits rise "slowly at first and then rapidly" as λ→μ. Adding the non-bottleneck resource leaves it idle (extra MDs idle when RNs are short). [P] Little 2011 §4.2.3(a)
- Original 1961 proof (OR 9(3):383–387) not read: doi 403. Citation [P] via Little 2011 abstract.

### Erlang

- Erlang B: c servers, no queue, gives blocking probability. Erlang C: gives the probability an arrival must wait. Both are birth-death (Markov) models. [S] `sources/wikipedia-erlang-unit.html`
- Source paper: "Solution of some Problems in the Theory of Probabilities of Significance in Automatic Telephone Exchanges", Elektroteknikeren 13, 1917. [S] same page. The 1909 paper is unread. [U]
- Erlang formulas "may fail when congestion is especially high causing unsuccessful traffic to repeatedly retry". [S] same page. This is directly relevant to 429-retry storms.

### Kingman

- Kingman, "The single server queue in heavy traffic", Proc. Cambridge Phil. Soc. 57(4):902, 1961. [P] metadata only (`sources/kingman-1961-landing.html`, paywalled, body unread)
- "VUT equation": mean G/G/1 wait ≈ product of utilization, variability, and service-time terms. [S] `sources/wikipedia-kingmans-formula.html`. Exact form E[Wq] ≈ (ρ/(1−ρ))·((c_a²+c_s²)/2)·τ: the math did not extract from the HTML. [U] (standard form; with c_a=c_s=1 it reduces to M/M/1 Wq = ρτ/(1−ρ), which is consistent)

### Amdahl → USL

- Amdahl: task with serial fraction σ on p processors gives S = p/(1+σ(p−1)), asymptote 1/σ. [P] Gunther 2008 eq. 1–3 (Amdahl 1967 cited as [2], original unread)
- Gustafson: if work scales with p, speedup ≈ σ+(1−σ)p, but "truly linear speedup has turned out to be difficult in practice". [P] Gunther 2008 eq. 4
- USL: C(p) = p / (1 + σ(p−1) + κp(p−1)). σ = contention (serialization/queueing). κ = coherency (inconsistent copies of data). [P] Gunther 2008 eq. 5
- Maximum at p\* = √((1−σ)/κ). "Beyond p\* the throughput becomes retrograde." Common with shared-writable data. [P] Gunther 2008 eq. 6
- Amdahl (linear denominator) "cannot predict the retrograde scalability commonly observed". [P] Gunther 2008 §6
- USL ≡ synchronous throughput bound of a machine-repairman (closed queue) with state-dependent service. Amdahl is a corollary. [P] Gunther 2008 abstract, Thm 2, Cor 1

### Reinertsen, *Principles of Product Development Flow* (2009). Not fetched, all [U]

- Queues are the main hidden cost in product development. They are invisible because the inventory is information, not parts. [U]
- Quantify cost of delay ($/time) to make queue trade-offs economic, not intuitive. [U]
- High utilization produces exponential queue growth, so do not run development at ~100% utilization. [U]
- Batch size: total cost is a U-curve of transaction cost vs holding cost. Reducing transaction cost (automation) moves the optimum to smaller batches. Small batches give faster feedback and lower variability. [U]
- WIP constraints: cap WIP to bound cycle time via Little. [U]

### Worked example: 1 human reviewer, N agents producing PRs

Setup (assumed numbers):
- One reviewer, mean review τ = 20 min, so μ = 3 PR/h.
- Agents open PRs at total rate λ. Each agent takes ~2 h per PR, so λ = N/2 per hour.
- ρ = λ/μ.

**M/M/1** (Poisson arrivals, exponential review times; c_a² = c_s² = 1). Formulas [U, standard]:
- Wq = ρ/(1−ρ)·τ
- W = τ/(1−ρ)
- L = ρ/(1−ρ)
- Lq = ρ²/(1−ρ)

| N agents | λ (PR/h) | ρ | ρ/(1−ρ) | Wq (wait) | W (wait+review) | L (open PRs) | Lq (queued) |
|---|---|---|---|---|---|---|---|
| 3 | 1.5 | 0.50 | 1 | 1×20 = 20 min | 40 min | 1 | 0.5 |
| 4.8 | 2.4 | 0.80 | 4 | 4×20 = 80 min | 100 min | 4 | 3.2 |
| 5.4 | 2.7 | 0.90 | 9 | 9×20 = 180 min | 200 min | 9 | 8.1 |
| 5.7 | 2.85 | 0.95 | 19 | 19×20 = 380 min | 400 min | 19 | 18.05 |
| ≥6 | ≥3 | ≥1 | ∞ | unbounded | — | — | — |

- Little's law cross-check at ρ=0.9: L = λW = 2.7/h × (200/60) h = 9. ✓ Matches L = ρ/(1−ρ).
- Going from 0.8 to 0.9 (+12.5% throughput) more than doubles the wait (80 → 180 min). Going to 0.95 (+5.6% more) doubles it again.

**Kingman (G/G/1)**: same ρ = 0.9 and τ = 20 min, different variability. Multiply the M/M/1 wait by (c_a²+c_s²)/2.
- Mixed PR sizes (heavy-tailed review time, c_s² = 1.5), Poisson arrivals (c_a² = 1): factor (1+1.5)/2 = 1.25, so Wq ≈ 9×1.25×20 = **225 min**.
- Synchronized fan-out (all agents spawned at once, PRs land in bursts, c_a² ≈ 4 [assumed]) with c_s² = 1: factor (4+1)/2 = 2.5, so Wq ≈ 9×2.5×20 = **450 min**.
- Small, uniform PRs (c_s² = 0.25), Poisson arrivals: factor (1+0.25)/2 = 0.625, so Wq ≈ 9×0.625×20 = **112.5 min**. If the small PRs also cut τ to 10 min (ρ = 0.45 at the same λ): Wq = (0.45/0.55)×0.625×10 ≈ **5.1 min**.
- The small-batch caveat: the same code split into k PRs multiplies λ by k. The gain only holds if review time per line drops (less context, fewer interactions). [U]

**Second reviewer (M/M/2, Erlang C)** at λ = 2.7, μ = 3 each:
- Offered load a = λ/μ = 0.9. Per-server ρ = 0.45.
- P(wait) = C(2, 0.9) = 0.279.
- Wq = P(wait)/(cμ − λ) = 0.279/(6 − 2.7) h = 0.0846 h ≈ **5.1 min**, vs 180 min with one reviewer. [U, standard Erlang C formula; arithmetic checked]

**Fan-out ceiling with coordination (USL)**, assumed σ = 0.05 (shared serial steps) and κ = 0.01 (pairwise merge/context conflicts):
- p\* = √(0.95/0.01) = √95 ≈ 9.7.
- C(5) = 5/(1+0.2+0.2) = 3.57
- C(8) = 4.19
- C(10) = 10/(1+0.45+0.9) = 4.26 (peak)
- C(12) = 4.18
- C(20) = 20/(1+0.95+3.8) = 3.48. Retrograde: 20 agents do less than 8.

**Amdahl reading**: if 20% of each task's wall-clock is serial human work (spec + review), σ = 0.2.
- 10 agents: S = 10/(1+0.2×9) = 3.57.
- Ceiling: 1/0.2 = 5, no matter how many agents.

### Rate limits as servers

- Concurrency limit c (max in-flight requests) = c servers. Requests beyond c wait, so use Erlang C for wait probability. If excess requests are dropped (429) instead, use Erlang B for blocking. [S] model mapping per Erlang page. Applying it to LLM APIs is [U, inference]
- Token/RPM bucket ≈ server with fixed rate μ = limit. Same ρ/(1−ρ) knee when total agent demand nears the limit. [U]
- Naive retries on 429 inflate λ exactly at saturation, which breaks Erlang and amplifies collapse. [S] (Erlang page: retry caveat). Mitigations: backoff with jitter (lowers c_a²), admission control / bounded subagent pool (WIP limit). [U]

## Top lessons for AI-era work

1. **Size fan-out to the reviewer, not the agent pool**: N_max ≈ 0.8 × μ_review × T_agent (20-min reviews, 2 h/agent PR → ~5 agents).
2. **Track open-PR count as the KPI**: Little says time-to-merge = open PRs / merge rate. If 9 PRs are open at 2.7/h, expect ~3.3 h each.
3. **Keep reviewer ρ ≤ 0.8**: past it, each extra agent buys little throughput and lots of wait (0.8 → 0.9: +12.5% throughput, 2.25× wait).
4. **Stagger subagent launches**: synchronized fan-out bursts double the queue wait vs smooth arrivals (Kingman c_a²).
5. **Small, uniform PRs cut both τ and c_s²**: the largest single lever (180 → ~5 min in the example).
6. **Measure σ and κ before scaling agents**: shared files, shared context, and merge conflicts are κ. Past √((1−σ)/κ) agents, total throughput drops.
7. **Shrink the serial human fraction**: automated checks and tests before human review, because 1/σ caps speedup.
8. **Treat API concurrency and RPM limits as servers**: bound the in-flight subagent pool and back off with jitter instead of retrying into a saturated limit.
9. **WIP-limit the queue**: refuse to spawn new agent tasks while open PRs > K. That bounds W = K/λ.
10. **Add review capacity only after cutting variability**, and keep it balanced. An extra non-bottleneck resource sits idle (Little 2011, ED case).

Related notes: [TPS WIP limits](../../2026-10-03-proven-legacy-standards/), [Brooks / estimation](../2026-10-03-estimation-project-failure/), [requisite variety / reviewer bandwidth](../2026-10-03-cybernetics/), [classic multi-agent](../2026-10-03-classic-multi-agent/).

## Unverified / caveats

- Little 1961 original: not read (doi.org 403 on all 3 fetch modes). Content cited via Little 2011.
- Amdahl 1967 AFIPS: not read (Berkeley URLs + Wayback failed). Formula is Gunther's restatement.
- Kingman 1961 body: paywalled. Exact formula [U]. Only the VUT structure is [S].
- Erlang 1909 paper unread. The 1917 citation is [S] (Wikipedia). Erlang C closed form used in the example is [U].
- Reinertsen 2009: entirely [U]. Book not accessible. No page or principle numbers given.
- Gunther's other USL papers (e.g. 1993 "simple capacity model", *Guerrilla Capacity Planning*) are unread. Only arXiv:0808.1431 was read.
- The worked example uses assumed parameters (τ = 20 min, 2 h/agent-PR, c_a² = 4 for bursts, σ = 0.05, κ = 0.01). These are illustrative, not measured.
- M/M/1 and Kingman assume a stable, open system. Real agent pipelines are closed-loop: agents wait on review feedback, which throttles λ. Human service rate also degrades with queue length (Little 2011 §4.1.1 analogue). Treat the numbers as lower bounds on pain near ρ→1.
- Web search was unavailable this run. No independent check of LLM-API rate-limit semantics.
