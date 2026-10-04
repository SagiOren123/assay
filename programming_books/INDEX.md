# programming_books index

One row per file. Rows are grouped by topic, and within each group the books that feed `research/TASKS.md` come first.

- **Identity** (author, edition, year, pages) comes from each file's own metadata or title page, checked 2026-10-04. A year is left blank when the file doesn't state it.
- **Main points** are written from general knowledge and have not been checked against the book [U]. The "Explore `programming_books/`" item in `research/TASKS.md` will verify them with page numbers.
- **Feeds** names the `research/TASKS.md` item or research run the book is a primary source for.

Local copies only: the books are kept out of git, and only this index is tracked.

## Craft: code, design, testing

| File | Book | Pages | Main points [U] | Feeds |
|---|---|---|---|---|
| `Object Oriented Software Construction-Meyer.pdf` | Meyer, *Object-Oriented Software Construction*, 2nd ed. | 1370 | Design by contract (pre/postconditions, invariants); open-closed principle; command-query separation; Eiffel | Design by contract pattern; `formal-methods-revival` |
| `Refactoring Improving the Design of Existing Code.epub` | Fowler, Beck, Brant, Opdyke, Roberts, *Refactoring*, 1st ed., 1999 | epub | Small behaviour-preserving steps under tests; code-smell catalogue; the rule of three (Roberts) | Rule of three pattern; mistake and repetition log |
| `Test-Driven Development By Example (Kent Beck).pdf` | Beck, *Test-Driven Development: By Example* | 217 | Red-green-refactor; small steps; test list; fake it until you make it | Property-based tests item |
| `Growing Object-Oriented Software, Guided by Tests.pdf` | Freeman & Pryce, *Growing Object-Oriented Software, Guided by Tests* | 385 | Outside-in TDD; walking skeleton; mock roles, not objects; listen to the tests | Property-based tests item |
| `Five Lines of Code_ How and when to refactor.epub` | Clausen, *Five Lines of Code*, 2021 | epub | Rule-based refactoring: functions of 5 lines or fewer; refactoring patterns driven by rules | Scaffold fading (rules vs judgement) |
| `Design-patterns-elements-of-reusable-object-oriented-software-Erich-Gamma-Richard-Helm.epub` | Gamma, Helm, Johnson, Vlissides, *Design Patterns*, 1994 | epub | 23 patterns; program to an interface; favour composition over inheritance | Explore item |
| `Head_First_Design_Patterns_..._2nd_Edition.pdf` | Freeman & Robson, *Head First Design Patterns*, 2nd ed. | 672 | GoF patterns taught visually | Explore item (keep this edition) |
| ``[O`Reilly. Head First] - Head First Design Patterns - [Freeman].pdf`` | *Head First Design Patterns*, probably the 1st ed. [U] | 681 | Same as above | Likely duplicate of the 2nd edition |
| `Clean Code Collection - Robert C. Martin.epub` | Martin, *The Clean Code Collection* (*Clean Code* + *The Clean Coder*), 2011 | epub | Naming, small functions, smells; professionalism and saying no | Explore item |
| `Agile Software Development.pdf` | Martin, *Agile Software Development: Principles, Patterns, and Practices*, ISBN 0-13-597444-5 (scan, no text layer; needs OCR) | 557 | SOLID principles; package design principles; agile practices | Explore item |
| `Object.Oriented.Analysis.and.Design.with.Applications.3rd.Edition.by.Booch.pdf` | Booch et al., *Object-Oriented Analysis and Design with Applications*, 3rd ed., Addison-Wesley Object Technology Series | 717 | OO analysis and design method; class and object modelling; UML notation | Explore item |
| `Dependency Injection - Principles Practices and Patterns - Steven van Deursen.epub` | van Deursen & Seemann, *Dependency Injection: Principles, Practices, Patterns*, 2019 | epub | Composition root; constructor injection; DI anti-patterns (service locator) | Explore item |
| `code-complete-2nd-edition-v413hav.pdf` | McConnell, *Code Complete*, 2nd ed. | 952 | Construction practices; defect data; managing complexity | `estimation-project-failure` (McConnell's estimation data) |
| `The Pragmatic Programmer ... 20th Anniversary Edition ....pdf` | Hunt & Thomas, *The Pragmatic Programmer*, 20th Anniversary ed. | 497 | DRY; tracer bullets; orthogonality; design by contract; broken windows | Design by contract pattern; mistake log |
| `sicp.pdf` | Abelson & Sussman, *Structure and Interpretation of Computer Programs* | 634 | Abstraction barriers; metalinguistic abstraction; interpreters | `foundational-software` |
| `Software-design-decoded-66-ways-experts-think.pdf` | Petre, van der Hoek & Quach, *Software Design Decoded* | 185 | 66 short observations of how expert designers work | `cognitive-apprenticeship` (expert behaviour) |
| `Hands-On Design Patterns with Swift.pdf` | Vilmart, Scalzo & De Simone, *Hands-On Design Patterns with Swift*, Packt, 2018 | 401 | GoF patterns in Swift | Low priority |

## Process and requirements

| File | Book | Pages | Main points [U] | Feeds |
|---|---|---|---|---|
| `Ivar_Jacobson_Object_oriented_software_engineering_a_use_case_driven_approach(1992).pdf` | Jacobson, Christerson, Jonsson & Övergaard, *Object-Oriented Software Engineering: A Use Case Driven Approach*, ACM Press, 1992 (scan, no text layer; needs OCR) | 546 | Origin of use cases; use-case-driven development | Spec handoff to agents vs commander's intent |
| `Writing Effective Use Cases.pdf` | Cockburn, *Writing Effective Use Cases*, pre-publication draft, 1999 | 204 | Goal levels; main success scenario plus extensions; stakeholders and interests | Spec handoff to agents vs commander's intent |
| `use-case_2.0_final_rev3.pdf` | Jacobson, Spence & Kerr, "Use-Case 2.0: The Hub of Software Development" (article) | 30 | Use-case slices combined with user stories, Scrum and Kanban | Spec handoff to agents |
| `User-Stories-Applied-Mike-Cohn.pdf` | Cohn, *User Stories Applied* | 291 | INVEST; acceptance criteria; story estimation | Spec handoff; estimates from logged times |
| `Extreme-programming-explained-embrace-change-2.pdf` | Beck, *Extreme Programming Explained*, 2nd ed. | 294 | Values and practices; short feedback loops; pair programming | Mistake log (feedback loops) |
| `the-essentials-of-modern-software-engineering-....epub` | Jacobson, Lawson, Ng, McMahon & Goedicke, *The Essentials of Modern Software Engineering*, 2019 | epub | Essence kernel: alphas with states, practices separated from methods | State-machine item (alpha states); research-scheme item |
| `Software-engineering-a-practitioners-approach.epub` | Pressman, *Software Engineering: A Practitioner's Approach* (edition not stated) | epub | Broad textbook: process models, quality, testing | Low priority |

## Architecture, data and systems

| File | Book | Pages | Main points [U] | Feeds |
|---|---|---|---|---|
| `Designing Data Intensive Applications by Martin Kleppmann.pdf` | Kleppmann, *Designing Data-Intensive Applications* | 613 | Replication, partitioning, consistency; logs and event sourcing; stream processing | Event sourcing and idempotency patterns |
| `Domain-Driven-Design.pdf` | Evans, *Domain-Driven Design*, final manuscript dated April 15, 2003 | 359 | Ubiquitous language; bounded contexts; aggregates; distillation | Controlled-vocabularies follow-up; explore item (keep this copy: it is complete) |
| `Domain Driven Design Tackling Complexity in the Heart of Software - Eric Evans.pdf` | Evans, *Domain-Driven Design* (published text; starts at Chapter One, no front matter) | 324 | Same as above | Likely duplicate |
| `Patterns of Enterprise Application Architecture - Martin Fowler.pdf` | Fowler, *Patterns of Enterprise Application Architecture* | 559 | Unit of work, repository, domain model vs transaction script | Explore item |
| `Clean Architecture A Craftsman's Guide to - Robert C. Martin.epub` | Martin, *Clean Architecture*, 2017 | epub | The dependency rule; boundaries; policy vs detail | Explore item |
| `software-architecture-in-practice-4.pdf` | Bass, Clements & Kazman, *Software Architecture in Practice*, 4th ed. | 460 | Quality attributes; tactics; ATAM evaluation | Research-scheme item (structured evaluation) |
| `The-Software-Architect-Elevator-Gregor Hohpe.epub` | Hohpe, *The Software Architect Elevator*, 2020 | epub | Linking strategy to engineering; decisions and options | Explore item |
| `Sam Newman-Building Microservices-O'Reilly Media (2015).pdf` | Newman, *Building Microservices*, 1st ed., 2015 | 473 | Service boundaries; independent deployment; resilience patterns | Backpressure and circuit breakers |
| `Mastering-API-Architecture-Design-Operate-and-Evolve-API-Based-Systems.pdf` | Gough, Bryant & Auburn, *Mastering API Architecture* | 289 | API design, gateways, versioning, ADRs | Research-scheme item (ADRs) |
| `Communication-Patterns-a-Guide-for-Developers-and-Architects.pdf` | Read, *Communication Patterns* | 394 | Diagrams, documentation and how to communicate as a developer | `pre-web-technical-writing`; research-scheme item |

## AI and ML

| File | Book | Pages | Main points [U] | Feeds |
|---|---|---|---|---|
| `AI Engineering.pdf` | Huyen, *AI Engineering* | 535 | Building on foundation models: evaluation, prompting, RAG, agents, finetuning | Model comparison (evaluation method); agent notes |
| `Hands-On-Large-Language-Models.pdf` | Alammar & Grootendorst, *Hands-On Large Language Models* (metadata lists Alammar only) | 598 | How LLMs work; embeddings; prompting; RAG; fine-tuning | Explore item |
| `NLP-with-Transformer-Models.pdf` | Tunstall, von Werra & Wolf, *Natural Language Processing with Transformers*, revised ed. | 409 | Hugging Face transformers in practice | Low priority |
| `Building-Machine-Learning-Powered-Applications-Going-from-Idea-to-Product.pdf` | Ameisen, *Building Machine Learning Powered Applications* | 308 | Product framing for ML; start simple; iterate on errors | Model comparison (error analysis) |
| `Practical-MLOps-Operationalizing-Machine-Learning-Models.pdf` | Gift & Deza, *Practical MLOps* | 461 | CI/CD for models; monitoring; drift | Low priority |
| `Explainable-AI-for-Practitioners.pdf` | Munn & Pitman, *Explainable AI for Practitioners*, early release, 2022 (74 pages, incomplete) | 74 | Feature attribution and explainability methods | Low priority |
| `Reinforcement-Learning-Industrial-Applications-of-Intelligent-Agents.pdf` | Winder, *Reinforcement Learning* | 408 | RL for industrial agents; reward design | `classic-multi-agent`; `cybernetics` |
| `Generative-Deep-Learning .pdf` | Foster, *Generative Deep Learning* | 456 | VAEs, GANs, autoregressive and diffusion models | Low priority |
| `Low-Code-AI-A-Practical-Project-Driven-Introduction-to-Machine-Learning.pdf` | Stripling & Abel, *Low-Code AI* | 328 | Intro to ML through AutoML and low-code tools | Low priority |
| `Practical-Machine-Learning-for-Computer-Vsion-....pdf` | Lakshmanan, Görner & Gillard, *Practical Machine Learning for Computer Vision* | 481 | Image ML end to end | Out of scope |
| `AI-at-the-Edge-Solving-Real-World-Problems-with-Embedded-Machine-Learning.pdf` | Situnayake & Plunkett, *AI at the Edge* | 492 | Embedded ML workflow | Out of scope |
| `Deep-Learning-for-the-Life-Sciences-....pdf` | Ramsundar, Eastman, Walters & Pande, *Deep Learning for the Life Sciences* | 238 | Deep learning for genomics, microscopy and drug discovery | Out of scope |
| `3D-Data-Science-with-Python-....pdf` | Poux, *3D Data Science with Python* | 957 | Point-cloud workflows | Out of scope |

## History

| File | Book | Pages | Main points [U] | Feeds |
|---|---|---|---|---|
| `We_Programmers_A_Chronicle_of_Coders_from_Ada_to_AI.pdf` | Martin, *We, Programmers: A Chronicle of Coders from Ada to AI*, Pearson, 2025 (76 PDF pages, but the index runs to book page 447, so the layout is compact; completeness not checked) | 76 | History of programming and programmers from Ada Lovelace to AI | `foundational-software`; `proven-legacy-standards` |

## Other: tools, languages, graphics, IoT

| File | Book | Pages | Main points [U] | Feeds |
|---|---|---|---|---|
| `The Linux Command Line-25.12.pdf` | Shotts, *The Linux Command Line*, 7th Internet ed. | 597 | Shell and command-line fundamentals | Out of scope |
| `_OceanofPDF.com_Total_Typescript_-_Matt_Pocock.pdf` | Pocock & Bell, *Total TypeScript: The Essentials* | 557 | TypeScript type system in practice | Out of scope (the `ts-*` skills already cover it) |
| `thebookofshaders.pdf` | Gonzalez Vivo & Lowe, *The Book of Shaders* (authors not stated in the file) [U] | 161 | Fragment shaders, step by step | Out of scope |
| `pdfcoffee.com_practical-shader-developmenpdf-pdf-free.pdf` | Halladay, *Practical Shader Development*, Apress, 2019 | 391 | Vertex and fragment shaders for games | Out of scope |
| `Shaders for Game Programming and Artists.pdf` | *Shaders for Game Programming and Artists*, Thomson Course Technology, 2004 | 513 | Shader techniques for games | Out of scope |
| `Programming-The-Internet-of-Things.pdf` | King, *Programming the Internet of Things* | 420 | IoT systems end to end | Out of scope |

## Housekeeping

- **Likely duplicates:**
  - *Head First Design Patterns*: the 2nd and probably the 1st edition.
  - *Domain-Driven Design*: the 2003 manuscript is complete; the other copy lacks its front matter.
- **Scans with no text layer:** Martin's *Agile Software Development* and Jacobson 1992 need OCR before they can be searched.
- **Incomplete or draft copies:**
  - *Explainable AI* is an early release.
  - *Writing Effective Use Cases* is the 1999 draft, not the 2000 published book.
