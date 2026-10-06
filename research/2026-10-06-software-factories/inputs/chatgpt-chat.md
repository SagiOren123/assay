
Software Factory in the AI-Agent Era

1. Research Question

What is a Software Factory, how has the concept evolved, how are modern organizations implementing AI-native software factories, and how can the concept be adapted into a practical tool/system for an individual developer or small engineering team?

Core question

How do we turn software development from a collection of ad-hoc coding sessions into a repeatable, automated, increasingly autonomous production system?

Secondary questions

What historically constituted a software factory?

How does the concept relate to software product lines, code generation, DevOps, CI/CD, internal developer platforms, and platform engineering?

What changes when AI agents become the production workers?

What capabilities are required for an AI-native software factory?

Which parts should be automated, and which should remain human-controlled?

How do organizations such as Stripe, Spotify, and StrongDM implement the concept?

Can the concept be reduced to a reusable architecture rather than a collection of company-specific practices?

Could the factory itself be packaged as a tool?

What would a minimal personal/developer-scale implementation look like?

What are the failure modes, limits, costs, and security implications?

2. Research Thesis / Working Hypothesis

Start with the following hypothesis and attempt to falsify it:

A modern software factory is not primarily a code-generation system. It is an engineering production system that combines standardized inputs, reusable knowledge/assets, AI agents, tools, isolated execution environments, orchestration, automated verification, and feedback loops to transform intent into validated software.

A second hypothesis:

The main change introduced by AI is not automation of individual coding tasks, but automation of a larger portion of the software-production pipeline.

A third:

As code generation becomes cheaper, verification, specification quality, context management, and human attention become the dominant constraints.

Do not assume any of these are true. Treat them as hypotheses to test against evidence.

3. Scope

The research should cover four layers.

Layer A — Historical Software Factory

Study the evolution:

1960s software engineering
        ↓
software factory idea
        ↓
software reuse
        ↓
software product lines
        ↓
automated code generation
        ↓
Microsoft Software Factories
        ↓
DevOps / CI/CD
        ↓
developer platforms

Goal:

Determine what the software-factory concept actually meant before AI.

Layer B — Modern Software Production Systems

Compare the factory concept with:

Software Product Line Engineering

DevOps

CI/CD

Internal Developer Platforms

Platform Engineering

Infrastructure as Code

code generators

scaffolding systems

build systems

automated testing

static analysis

automated migrations

Goal:

Identify what is genuinely distinctive about a software factory versus simply giving an existing development process a new name.

Layer C — AI / Agentic Software Factory

Research modern implementations involving:

coding agents

background agents

autonomous coding

multi-agent systems

agent orchestration

sandboxed execution

automated testing

evaluation harnesses

scenario testing

repository context systems

automated code review

automated PR generation

deployment automation

production feedback

Primary case studies should include, where sufficient primary evidence exists:

Stripe / Minions

Spotify / Honk

StrongDM / Software Factory

Microsoft / related AI software-engineering research

other organizations with documented production systems

Goal:

Determine what an AI-native factory actually looks like in practice.

Layer D — Practical Implementation

Move from research to engineering.

Answer:

If we wanted to build one ourselves, what would we actually build?

Investigate:

architecture

interfaces

workflows

agent roles

tools

state

artifact management

context management

verification

orchestration

sandboxing

observability

policies

human approval points

cost controls

Then build a small prototype.

4. Terminology Research

Create a terminology map before drawing architectural conclusions.

Term

Research question

Software Factory

What is the canonical meaning?

Software Product Line

What ideas overlap?

Software Factory Pattern

Is there a formal pattern?

AI Software Factory

What does the modern usage add?

Agentic Software Engineering

How is it different?

Coding Agent

Where does it sit in the factory?

Dark Factory

What level of autonomy does it imply?

Developer Platform

Is this infrastructure for the factory?

CI/CD

Which factory stage does it cover?

Software Supply Chain

How does it relate to production?

Deliverable:

analysis/terminology.md

The objective is to avoid building the research around ambiguous buzzwords.

5. Historical Research

Study the major stages of the concept.

5.1 Early software factory

Research the original industrialization proposals and the problems they attempted to solve.

Questions:

What problem was the factory supposed to solve?

What did "industrialization" mean?

Which manufacturing concepts were borrowed?

What assumptions were made about software?

5.2 Japanese software factories

Study the organizational and process-oriented interpretation.

Questions:

How was reuse achieved?

How were processes standardized?

How was quality controlled?

How was organizational knowledge captured?

What actually improved productivity?

5.3 Software Product Lines

Study:

commonality

variability

core assets

feature models

product derivation

reuse economics

Key question:

Is an AI software factory essentially a software product line whose production process is now operated partly by agents?

5.4 Microsoft Software Factories

Study the combination of:

models

DSLs

patterns

frameworks

templates

generators

tooling

development guidance

Key question:

What does "encode engineering knowledge into tooling" teach us about AI skills, prompts, context, and agent tools?

6. Modern AI Case Studies

For every organization, use the same analysis template.

Case Study Template

Organization

<name>

System

<factory / agent system name>

Problem

What engineering bottleneck were they trying to solve?

Inputs

What enters the system?

Examples:

issue
task
specification
migration request
incident
natural-language intent

Production system

Document:

agent(s)
tools
environment
repository access
context
orchestration
state

Verification

Document:

unit tests
integration tests
CI
static analysis
scenario tests
evaluation harnesses
human review

Output

Examples:

commit
PR
migration
release
deployment

Autonomy

Classify:

interactive
semi-autonomous
background
end-to-end
dark factory

Human role

What still requires human intervention?

Bottlenecks

What became the limiting factor?

Measured results

Capture only quantified results supported by primary evidence.

Failure modes

What doesn't work?

Factory lessons

What can be generalized beyond this company?

7. Build a Reference Architecture

After the case studies, derive a technology-neutral architecture.

Proposed starting model:

                    ┌──────────────┐
                    │    INTENT    │
                    │ issue/spec   │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │   PLANNER    │
                    └──────┬───────┘
                           ↓
             ┌──────────────────────────┐
             │      FACTORY CONTROL     │
             │                          │
             │ workflow / state / queue │
             └────────────┬─────────────┘
                          ↓
                 ┌────────────────┐
                 │     AGENT      │
                 └───────┬────────┘
                         ↓
        ┌────────────────┼────────────────┐
        ↓                ↓                ↓
     context           tools          environment
        │                │                │
        └────────────────┼────────────────┘
                         ↓
                    implementation
                         ↓
              ┌──────────────────────┐
              │      VERIFY          │
              │                      │
              │ tests                │
              │ static analysis      │
              │ security             │
              │ performance          │
              │ behavioral evals     │
              └──────────┬───────────┘
                         ↓
                    QUALITY GATE
                    /          \
                 FAIL           PASS
                  ↓              ↓
               retry          artifact
                  │              ↓
                  └───────→    release
                                 ↓
                              feedback
                                 │
                                 └──────→ factory

Treat this as a hypothesis to refine through the research.

8. Identify the Factory's Primitive Components

Research whether an AI software factory can be decomposed into a small set of primitives.

Candidate primitives:

Intent

task / requirement / specification

Context

repository
documentation
architecture
history
code graph
external knowledge

Agent

reasoning + planning + execution

Skill

A reusable procedure for performing a type of work.

Examples:

debug
profile
static-analysis
migrate
test
research
review

Tool

A capability exposed to an agent.

Examples:

git
shell
compiler
browser
database
profiler
CI
issue tracker

Environment

A controlled execution boundary.

Examples:

container
VM
devbox
ephemeral workspace

Artifact

Anything produced by a production step.

plan
patch
commit
PR
binary
container
deployment
report

Verifier

System that decides whether an artifact satisfies requirements.

Orchestrator

Controls:

execution
state
dependencies
retries
parallelism
handoffs
budgets

Feedback

Information returned to the factory.

test result
CI result
runtime telemetry
human review
incident
user feedback

Determine whether these primitives are sufficient.

9. Research the Production Lifecycle

Describe a factory as a lifecycle rather than merely an architecture.

1. Intake
2. Understand
3. Research
4. Specify
5. Plan
6. Produce
7. Verify
8. Review
9. Integrate
10. Deploy
11. Observe
12. Learn

For every stage determine:

human responsibility

agent responsibility

deterministic automation

required context

outputs

validation

failure/retry strategy

Create:

analysis/lifecycle.md

10. Human vs Agent Responsibility

One of the central research questions should be:

What should humans continue to do when agents become capable of performing more of the production pipeline?

Build a responsibility matrix:

Activity

Human

Agent

Deterministic automation

Product intent

✓

assist



Architecture

✓

assist



Research



✓

✓

Implementation



✓

✓

Testing



✓

✓

Static analysis





✓

Code review

✓

✓

✓

Security checks

✓

assist

✓

Deployment

approval

✓

✓

Production monitoring

✓

assist

✓

Don't treat this table as predetermined. Populate it from evidence.

11. Verification Research

Make this a major research track.

Ask:

How do you reliably know that software produced by an agent is correct?

Investigate:

Traditional verification

unit tests

integration tests

end-to-end tests

static analysis

type checking

linting

security analysis

AI-era verification

evaluation harnesses

behavioral tests

scenario testing

generated test cases

independent reviewer agents

simulation

digital twins

differential testing

fuzzing

property-based testing

benchmark suites

Important distinction:

"Does the code pass its tests?"

versus:

"Did the system actually satisfy the intended behavior?"

StrongDM's approach is particularly useful as a case study here.

12. Factory Feedback Loops

Research what information should feed back into the factory.

Potential loops:

production failure
      ↓
new test

agent failure
      ↓
new skill

repeated bug
      ↓
new static check

repeated implementation
      ↓
new reusable component

slow workflow
      ↓
new automation

review failure
      ↓
new verification rule

This is potentially the most important mechanism for making the factory compound over time.

13. Measuring a Software Factory

Do not measure only agent output.

Define metrics around:

Throughput

verified changes / day

Lead time

intent → production

Human attention

human minutes / accepted change

Verification effectiveness

defects caught automatically
/
total defects

Rework

failed attempts
+
reverted changes
+
manual corrections

Factory improvement

cost of task N
vs.
cost of equivalent task N+k

The last metric tests whether the factory is actually learning.

14. Failure Modes

Research these explicitly.

Specification failures

Agent correctly implements the wrong thing.

Context failures

Agent lacks important repository/system knowledge.

Verification failures

Tests do not represent the real requirements.

Agent failures

Hallucination, incorrect reasoning, infinite loops, poor tool usage.

Systemic failures

A flawed factory produces many flawed changes efficiently.

Security failures

Agents have excessive permissions or access to sensitive systems.

Cost failures

Large-scale agent execution becomes economically inefficient.

Review bottleneck

Agents increase output faster than humans can review it.

Complexity explosion

A multi-agent system becomes harder to understand than the original engineering process.

Automation complacency

Humans stop exercising necessary judgment because the factory appears reliable.

15. Build-vs-Buy / Tool Survey

Survey existing tools and classify them by factory capability.

Possible categories:

Agent runtime
Agent orchestration
Coding agent
Repository context
Code indexing
Sandboxing
CI/CD
Testing
Evaluation
Static analysis
Security
Observability
Workflow management
Artifact storage
Developer portals

Then classify each tool:

Tool

Agent

Orchestration

Context

Execution

Verification

Deployment

Tool A

✓



✓

✓





Tool B



✓





✓



...













The goal isn't to create a giant tool catalog.

The goal is to identify missing factory primitives.

16. Design a Minimal Personal Software Factory

After completing the research, deliberately avoid implementing everything.

Build the smallest useful system:

              TASK
                ↓
            planner
                ↓
             agent
                ↓
          isolated repo
                ↓
          implementation
                ↓
        automated checks
                ↓
          quality gate
          /          \
       fail          pass
        ↓              ↓
      retry           PR

Suggested first version:

CLI
 ↓
task specification
 ↓
agent execution
 ↓
Git worktree
 ↓
tests/lint/typecheck
 ↓
structured result
 ↓
commit / PR

No multi-agent swarm initially.

No elaborate orchestration.

No autonomous deployment.

The objective is to validate the factory abstraction, not build a giant AI framework.

17. Turn It Into a Tool

Once the conceptual model is validated, investigate what the factory itself should look like as a product.

Possible interface:

factory run <task>
factory plan <task>
factory research <question>
factory implement <plan>
factory verify <artifact>
factory review <change>
factory status
factory inspect <run>

Potential project structure:

software-factory/
├── factory/
│   ├── orchestrator
│   ├── agents
│   ├── skills
│   ├── tools
│   ├── environments
│   ├── verification
│   └── artifacts
│
├── workflows/
├── policies/
├── templates/
├── evaluations/
├── scripts/
└── docs/

Research whether these abstractions should live in:

a CLI

a local daemon

a repository-local framework

a GitHub application

a CI service

an agent runtime

or some combination

18. Prototype Experiments

Use controlled experiments rather than demonstrations.

Experiment A — Human vs agent

Implement the same task:

human only
vs.
interactive agent
vs.
factory

Measure:

time

failures

review effort

final quality

Experiment B — Add verification

Compare:

agent → result

against:

agent → tests/static analysis → result

Measure defect escape rate.

Experiment C — Add reusable skills

Run several similar tasks.

Measure whether:

task N

gets faster/better after the factory learns from:

tasks 1..N-1

Experiment D — Background execution

Compare:

interactive coding

against:

background autonomous execution

Measure human attention required.

Experiment E — Independent verification

Compare:

agent writes + agent tests

against:

agent writes + independent verifier

This tests whether separation between producer and verifier materially improves reliability.

19. Final Deliverables

The completed research run should produce:

README.md

Containing:

research question

scope

methodology

key findings

verdict

confidence

unresolved questions

analysis/
├── history.md
├── terminology.md
├── software-product-lines.md
├── modern-factory.md
├── ai-factory.md
├── case-studies.md
├── architecture.md
├── lifecycle.md
├── verification.md
├── economics.md
├── failure-modes.md
└── implementation.md

sources/

Containing primary-source material and source notes.

prototype/

Containing the experimental implementation.

experiments/

Containing reproducible experiments and measurements.

20. Evidence Standard

Use a hierarchy:

Tier 1 — Primary

original papers

official technical documentation

engineering blog posts by the organization

architecture papers

talks by system authors

source code

Tier 2 — Strong secondary

respected academic surveys

technical books

independent engineering analyses

Tier 3 — Weak secondary

blog posts

articles

social media

vendor marketing

For major claims, prefer Tier 1.

Especially distinguish:

documented fact
        ≠
company claim
        ≠
researcher's interpretation
        ≠
your hypothesis

21. Final Research Questions

The research should ultimately answer these questions:

Concept

What is a Software Factory?

History

What ideas from older software factories remain relevant?

AI transition

What fundamentally changes when an AI agent becomes a production worker?

Architecture

What components are required to operate an AI-native factory?

Process

How does work actually flow through one?

Verification

How can autonomous software production remain trustworthy?

Economics

Where does the bottleneck move as code generation becomes cheaper?

Adaptation

Which existing engineering practices should be retained, replaced, or automated?

Tooling

Can the factory itself be packaged as a reusable developer tool?

Personal implementation

What is the smallest useful software factory that one engineer could build?

Long-term

Does the factory become more valuable as it accumulates skills, reusable assets, tests, context, and operational knowledge?

22. Expected Final Verdict

Do not write the verdict in advance, but aim for a final answer structured like:

VERDICT

Software Factory is / is not a distinct engineering paradigm.

What is old:
...

What is genuinely new:
...

What AI changes:
...

The essential factory primitives:
...

The dominant bottleneck:
...

Minimum viable factory:
...

What should remain human:
...

What should be automated:
...

What should become a reusable asset:
...

Recommended implementation:
...

The strongest outcome would not simply answer “what is a Software Factory?”

It would produce a defensible model of:

                    SOFTWARE FACTORY
                           │
          ┌────────────────┼────────────────┐
          │                │                │
       THEORY          PRACTICE         PROTOTYPE
          │                │                │
     history +        real-world         your own
     literature        systems           factory
          │                │                │
          └────────────────┼────────────────┘
                           ↓
                   GENERAL MODEL
                           ↓
                 REUSABLE TOOLING

That gives the research a natural progression from understanding → comparison → abstraction → implementation → validation, rather than stopping at a literature review.