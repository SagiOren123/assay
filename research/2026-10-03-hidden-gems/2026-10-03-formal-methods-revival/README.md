# Formal methods revival: old tools made cheap by LLM-written specs — 2026-10-03

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

## Question

Writing specs used to be the expensive part of formal methods. LLMs can now draft specs, properties and proofs. Which older tools does that make worth adopting in an AI coding workflow today? Scope: model checking (SPIN, Alloy, TLA+), property-based testing (QuickCheck, Hypothesis), Hoare-style contracts and verifiers (Dafny, Frama-C, SPARK), refinement types, and bounded model checking (CBMC). For each: origin, industrial track record with numbers, historical cost, and 2023–2026 evidence on LLMs writing specs, properties or proofs.

## Method

- Desk research, 2026-10-03/04. Read arXiv abstract pages for the LLM papers. Read the AWS Dafny paper PDF and Anthropic's PBT post in full text. Search-snippet text only for the older industrial cases.
- Saved in `sources/`: 8 arXiv abstract pages (`arxiv-*.html`), `formally-verified-cloud-scale-authorization.pdf`, `property-based-testing.html` (Anthropic), and the NVIDIA/AdaCore SPARK case-study PDF.
- Blocked: CACM "Systems Correctness Practices at AWS" (403 on direct fetch, browser UA and Wayback; ACM Queue mirror also failed). The CBMC boot-code PDF (UCL) also failed.
- Markers: **[P]** read at the primary source · **[S]** seen only through a search snippet or secondary text, with the primary cited but not read · **[U]** unverified.
- TLA+ at AWS is already covered in the sibling note [`../2026-10-03-proven-legacy-standards/`](../../2026-10-03-proven-legacy-standards/README.md) and is not redone here. The broader canon is in [`../2026-10-03-foundational-software/`](../../2026-10-03-foundational-software/README.md).

## Verdict

**Adopt now, in this order:**
1. **Property-based testing** (Hypothesis / fast-check / proptest). Cheapest tool, and it has the best evidence that LLMs write useful properties *and* find real bugs with them.
2. **LLM-written contracts/postconditions as executable asserts.** Use them to gate generated code.
3. **TLA+ (or P) for concurrent/distributed designs.** Let the LLM draft the spec. A human reviews the spec, not the proof.
4. **Dafny or Verus for small, critical, pure kernels.** Proof generation is the part LLMs now do well.
5. **CBMC/Kani harnesses for C/Rust memory-safety hotspots.**

**Watch, don't adopt broadly:** refinement types (LiquidHaskell, ecosystem-bound), Frama-C/SPARK (only if you are already in C/Ada safety work), Alloy (good for data-model design, thin LLM evidence), SPIN (superseded for new work by TLA+/P).

**Core finding:** LLMs moved the bottleneck from *writing proofs* to *validating specs*. Proof checkers reject hallucinated proofs, but nothing rejects a wrong spec. The serious users all add an independent check on the spec itself: differential testing against 10^15 production samples at AWS, consistency checks in Clover, and mutant discrimination in nl2postcond. Budget for that step, or the proofs certify the wrong thing.

## Comparison table

| Tool / technique | Origin | Industrial record (numbers) | Historical cost | LLM evidence 2023–26 | Adopt now? |
|---|---|---|---|---|---|
| **PBT**: QuickCheck → Hypothesis | Claessen & Hughes, ICFP 2000; Hypothesis (MacIver) ~2013 | Volvo AUTOSAR: 3000+ spec pages modelled, 200+ issues [S] | Low tool cost; writing properties is the skill | Agentic PBT on 100+ PyPI pkgs: 56% of sampled reports valid, top-ranked 86% [P]; PBT from docs: valid+sound in 2.4 samples [P] | **Yes, first** |
| **Contracts / postconditions** (Hoare 1969, DbC) | Hoare CACM 1969; Meyer/Eiffel 1986 | see sibling (DbC) | Annotation effort per function | nl2postcond: postconditions caught 64 real Defects4J bugs [P] | **Yes** (as runtime asserts) |
| **Dafny** (auto-active verifier) | Leino, MSR, LPAR 2010 | AWS authz engine: 1B calls/s, 4-yr rewrite, 3× faster, deployed 2024 "without incident" [P] | Expert-years; proof brittleness | DafnyBench 68% (2024) [P]; vericoding 82% Dafny, Dafny 68%→96% in a year [P]; Clover up to 87% accept, 0 adversarial accepted [P] | **Yes, for small critical kernels** |
| **Verus** (Rust, Dafny-like) | MSR/CMU ~2023 | (no public numbers found) | High | AutoVerus >90% of 150 tasks, OOPSLA 2025 [P]; vericoding 44% [P] | Trial |
| **TLA+** | Lamport 1990s | AWS (see sibling) | Weeks to learn; spec writing | LLM-drafted TLA+: no primary benchmark read [U] | **Yes, for distributed designs** |
| **Alloy** | Jackson, MIT, ~2000–02 | academic/design use; no industrial numbers read [U] | Low (lightweight, bounded) | LLM repair of Alloy specs: dual-agent beats prior APR [S] | Watch |
| **SPIN** (Promela) | Holzmann, Bell Labs, from 1980; free since 1991 | ACM System Software Award 2002 [P] | Model-building effort | none found | No (use TLA+/P) |
| **Frama-C / ACSL** | CEA LIST, ~2008 | (not verified here) | High annotation cost | AutoSpec: 79% of programs verified, 1.592× prior, x509-parser [P] | Only for existing C safety work |
| **SPARK** (Ada subset) | Praxis/Altran → AdaCore | NVIDIA firmware adoption [S]; Tokeneer 9,939 LOC, 260 days, 5 defects [S] | High; Ada ecosystem | none found | Only if already Ada |
| **Refinement types** (Liquid Types) | Freeman & Pfenning PLDI 1991; Rondon/Kawaguchi/Jhala PLDI 2008 | niche (Haskell) | Days–weeks per package (per XO authors) [S] | XO (ICSE 2025): refinement types for up to 94% of functions [S] | Watch |
| **BMC: CBMC / ESBMC / Kani** | Clarke, Kroening, Lerda, TACAS 2004 | AWS boot code proven memory safe, CAV 2018 [S] | Harness + environment models | ESBMC-AI: BMC counterexample → LLM fix → re-verify, 50k C programs [P] | **Yes, for C/Rust hotspots** |

## Body

### Why now: the cost argument

- Historical cost is dominated by humans writing specs and proofs. seL4 (2009): 8,700 lines of C, 20 person-years, 200k lines of Isabelle proof, i.e. "23 lines of proof and half a person-day for every single line of implementation" [S: Kleppmann citing Klein et al. SOSP 2009, [post](https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html)].
- Kleppmann's thesis: LLMs write proofs and the checker rejects nonsense, so the cost collapses. His caveat is that "the challenge will move to correctly defining the specification" [P, author page, opinion].
- Even at AWS, effort on the Dafny project split evenly three ways: (i) spec, proofs and implementation; (ii) compilation; (iii) testing and validation [P, [AWS paper](https://www.amazon.science/publications/formally-verified-cloud-scale-authorization), ICSE 2025]. The proof work LLMs automate is at most about a third of that effort.

### Property-based testing

- **Origin:** QuickCheck, Claessen & Hughes, ICFP 2000 ([doi](https://doi.org/10.1145/351240.351266)) [S, not re-read]. Hypothesis carries it into Python; Hatfield-Dodds, a Hypothesis core maintainer, co-authored the 2025 agentic paper [P].
- **Industrial:** QuickCheck at Volvo Cars on AUTOSAR. 3000+ pages of spec turned into models, 200+ issues found, including issues in the standard itself [S, Hughes, "Experiences with QuickCheck", [Chalmers record](https://research.chalmers.se/en/publication/232550)]. AWS also lists PBT among its correctness practices [S, CACM June 2025, Brooker & Desai; primary blocked].
- **LLMs:**
  - Vikram, Lemieux, Sunshine, Padhye ([arXiv 2307.04346](https://arxiv.org/abs/2307.04346)): best setup gets a valid, sound PBT in 2.4 samples on average; GPT-4 got 21% of doc-extractable properties correct [P].
  - Maaz, DeVoe, Hatfield-Dodds, Carlini ([arXiv 2510.09907](https://arxiv.org/abs/2510.09907), NeurIPS 2025 workshop/track [S]): an agent reads code and docs, proposes properties, writes Hypothesis tests and triages failures. Of 984 reports, 50 were sampled: 56% valid bugs, 32% worth reporting. With a rubric ranking, 86% of top reports were valid. Patches were merged in NumPy and HF tokenizers [P, [Anthropic post](https://www.anthropic.com/research/property-based-testing), 2026-01-14].
  - Known failure: dateutil `easter()` was flagged as a bug but was intended behaviour. Properties inferred from code with implicit semantics produce false positives [P].
- **Why first:** no new language and no proof engineer. Counterexamples are concrete, so a human checks them quickly. It runs in the existing test suite.

### Contracts / Hoare logic → postconditions

- Origin is Hoare 1969 ("An axiomatic basis for computer programming", CACM) [S]. DbC and Power of 10 assertions are in the sibling note.
- Endres, Fakhoury, Chakraborty, Lahiri, FSE 2024 ([arXiv 2310.01831](https://arxiv.org/abs/2310.01831)): LLMs turn natural-language docs into postconditions that are "generally correct and able to discriminate incorrect code". They caught 64 real Defects4J bugs [P].
- Agent use: have the LLM write `assert`/`ensures` from the docstring *before* writing the body. Then run tests or PBT against those asserts.

### Dafny / Verus (auto-active verification)

- **Industrial:** AWS AuthV2. Invoked >1B times/s across >200 services. Written in Dafny and compiled to idiomatic Java, 4 years of work, 3× faster than V1, deployed early 2024 "without incident". The spec was validated by differential/shadow testing against 10^15 production samples. Proof brittleness ("proof instability") was a named pain point [P, `sources/formally-verified-cloud-scale-authorization.pdf`].
- **LLMs:**
  - DafnyBench ([2406.08467](https://arxiv.org/abs/2406.08467)): 750+ programs, ~53k LOC; best model 68% (mid-2024) [P].
  - Vericoding benchmark ([2509.22908](https://arxiv.org/abs/2509.22908), Sep 2025): 12,504 specs. Success rates: Dafny 82%, Verus 44%, Lean 27%. Natural-language descriptions "do not significantly improve performance". Pure Dafny verification went from 68% to 96% in about a year [P].
  - Clover ([2310.17807](https://arxiv.org/abs/2310.17807)): cross-checks code, docstring and spec. Accepts up to 87% of correct instances and 0 adversarial ones. Found 6 wrong programs in the human-written MBPP-DFY-50 [P].
  - AutoVerus ([2409.13082](https://arxiv.org/abs/2409.13082), OOPSLA 2025): >90% of 150 Rust proof tasks, more than half within 30 s or 3 LLM calls [P].
- **Read:** given a spec, the proof is close to solved for small programs in Dafny. Writing the spec is the open problem.

### Frama-C / SPARK

- AutoSpec, Wen et al. ([2404.00762](https://arxiv.org/abs/2404.00762)): LLM plus static analysis plus a verifier synthesize ACSL specs for Frama-C. 79% of programs verified, 1.592× the prior approach, applied to a real x509-parser [P]. (Published at CAV 2024 [U].)
- SPARK: NVIDIA chose SPARK over C/C++ for security-critical firmware. Generated assembly "almost identical", no performance difference [S, [AdaCore case study](https://www.adacore.com/uploads/case-studies/NVIDIA-Adoption-of-SPARK-Ushers-in-a-New-Era-in-Security-Critical-Software-Development.pdf), saved but only skimmed]. Tokeneer: 9,939 LOC, 260 days, 5 defects [S, snippet; primary not located].
- No LLM-for-SPARK study found [U].

### Model checking: SPIN, Alloy, TLA+

- SPIN: built at Bell Labs from 1980, free since 1991, ACM System Software Award (April 2002), BSD-licensed since 2016, last release 6.5.1 (2020) [P, [spinroot](https://spinroot.com/spin/whatispin.html)]. The original paper is Holzmann, IEEE TSE 1997 [S]. No LLM evidence found. Effectively in maintenance mode.
- Alloy: Jackson, "Alloy: a lightweight object modelling notation", TOSEM 2002 [S]. LLM *repair* of Alloy specs works, and a dual-agent setup with auto-prompting beats prior Alloy repair tools ([arXiv 2404.11050](https://arxiv.org/abs/2404.11050)) [S]. No generation-from-NL benchmark read.
- TLA+: see sibling. AWS now also uses P, a state-machine language closer to code [S, CACM 2025].

### Refinement types

- Origin: Freeman & Pfenning, PLDI 1991; Liquid Types, Rondon, Kawaguchi & Jhala, PLDI 2008 [S].
- XO (ICSE 2025, "Neurosymbolic Modular Refinement Type Inference") uses LiquidHaskell as the oracle. A fine-tuned 3B StarCoder annotated up to 94% of functions in 3 packages "in a few hours", against expert days to weeks [S, [ICSE page](https://conf.researchr.org/details/icse-2025/icse-2025-research-track/115/Neurosymbolic-Modular-Refinement-Type-Inference)].
- Blocker: the ecosystem (Haskell; Flux for Rust [U]). Most of the benefit carries over to mainstream languages as validated types (Pydantic, branded types) plus PBT.

### Bounded model checking (CBMC / ESBMC / Kani)

- CBMC: Clarke, Kroening, Lerda, TACAS 2004 [S]. AWS proved its data-centre boot code memory safe with CBMC, which needed linker-script and MMIO modelling, Cook et al. CAV 2018 [S, [Amazon Science](https://www.amazon.science/publications/model-checking-boot-code-from-aws-data-centers); PDF fetch failed].
- ESBMC-AI ([2305.14752](https://arxiv.org/abs/2305.14752)) loops counterexample → LLM patch → re-verify, evaluated on 50k FormAI C programs [P]. Success rate not stated in the abstract [U].
- Agent fit: the BMC counterexample is precise, machine-readable feedback, which is ideal for a repair loop.

## Top lessons for AI-era work

1. **Make PBT the default test an agent writes for any pure function.** Hypothesis/fast-check: about 2–3 samples per sound property, and real bugs in NumPy-class code.
2. **Spec first, then code:** the agent writes `ensures`/asserts from the docstring before the body. nl2postcond shows these catch real bugs.
3. **Review specs, not proofs.** The checker validates proofs. Human attention goes to whether the spec says the right thing.
4. **Validate the spec independently** with a differential test against the old implementation, a Clover-style code↔doc↔spec consistency check, or mutation discrimination.
5. **Close the loop on machine feedback.** Feed verifier errors, BMC counterexamples and PBT shrunk inputs straight back to the agent; AutoVerus and ESBMC-AI are built on this.
6. **Use Dafny for small, critical, pure cores.** LLMs reach 82–96% on proof generation there. Do not try to verify the whole app.
7. **Model distributed designs in TLA+/P before coding.** The LLM drafts and TLC finds the interleaving bugs. A design doc becomes a checkable artifact.
8. **Expect false positives from inferred properties.** Add a ranking or triage step before a human sees the bug report, as Anthropic did (top-ranked reports 86% valid vs 56% unranked).
9. **Natural-language prose does not substitute for the formal spec.** In vericoding, adding NL descriptions did not help, so formal intent has to live in the spec.

## Unverified / caveats

- CACM 2025 "Systems Correctness Practices at AWS" was not read (403, mirror failed), so the AWS PBT, P and Kani claims are [S].
- CBMC boot-code paper (CAV 2018) was not read (PDF fetch failed). The claim comes from the Amazon Science abstract snippet [S].
- The 68%→96% Dafny figure in vericoding is from the abstract. Which benchmark subset, and whether it is contamination-free, was not checked [U].
- Benchmarks (DafnyBench, vericoding, AutoVerus) are small programs. Transfer to large codebases is unmeasured. Training-data contamination is a known risk for public Dafny/MBPP sets [U].
- Vikram et al. venue unknown (arXiv only as read). The NeurIPS listing for Maaz et al. comes from a search result [S].
- XO 94%, the Alloy LLM-repair results, Tokeneer numbers, the NVIDIA SPARK details and the QuickCheck/Volvo numbers are from snippets, not read in full [S].
- Origin papers (Hoare 1969, QuickCheck 2000, Alloy 2002, SPIN TSE 1997, CBMC 2004, Liquid Types 2008, Dafny 2010) are cited from memory/snippets, not re-read [S].
- No primary benchmark was found for LLM-written TLA+ specs, nor for LLM + SPARK or SPIN. That is an evidence gap, not evidence of failure.
- ESBMC-AI's repair success rate is not in the abstract [U].
- The adoption ranking is my inference from the evidence above, and nothing here was trialled in this workspace.
