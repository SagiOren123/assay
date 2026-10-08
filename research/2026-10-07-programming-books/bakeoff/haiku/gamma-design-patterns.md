# gamma-design-patterns: extraction

## 1. Identity

- Title: "Design Patterns: Elements of Reusable Object-Oriented Software" (cover; chunk 001 l.68-69).
- Authors: Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides (cover l.70; title page l.70; dedication pp. after l.83-90).
- Foreword: Grady Booch (l.195-199). Preface signed Mountain View / Montreal / Urbana / Hawthorne, "August 1994" (l.193, [L351]).
- Publisher: Addison-Wesley, Professional Computing Series (l.27, l.71; Pearson Education Corporate Sales, l.75-76). Series consulting editor: Brian W. Kernighan (l.28).
- Copyright: "Copyright © 1995 by Addison-Wesley" (l.79, [L151]). ISBN 0-201-63361-2; "37th Printing March 2009" (l.82). LoC CIP data l.78.
- Edition: the text does not state an edition number. Only printing date given (37th printing, March 2009). The series list (l.37-38) also names a "Design Patterns CD" companion; not part of this text.
- Printed page basis: catalog and cross-references give printed page numbers (e.g. "Abstract Factory ( 87 )", l.281). The .txt has no page markers; cites below use printed page (p.N) where the book gives it, else [Lnnn] (anchors stop at [L1951], chunk 005; chunks 006-013 have none).

## 2. Pages read

- All 13 chunks read in order, with Read in ranges (001: l.1-330; 002: l.1-167; 003: l.1-180; 004: l.1-220; 005: l.1-255; 006: l.1-240; 007: l.1-252; 008: l.1-248; 009: l.1-258; 010: l.1-280; 011: l.1-244; 012: l.1-351; 013: l.1-1301). Total 4,310 chunk lines.
- Front matter, catalog list, Guide to Readers, Foreword, Preface: read (001).
- Index (013, l.42-1254) and bibliography (013, l.1-41): read in full but quickly; index used only to cross-check printed pages (e.g. "redesign, causes of 24", "how to use 29").
- Appendices A-C, notes, footnotes: read (011 end, 013 end).
- Gaps: none in reading. Limits: no printed page markers in the .txt; [Lnnn] anchors absent after L1951, so Chapters 3-5 and later are cited by pattern start page (p.N from catalog) plus section name.

## 3. Patterns and guidelines

Evidence key: opinion = author opinion; proc = procedure; ex = worked example (Lexi or sample code); exp = experience report (Known Uses / authors' practice); def = definition; data = measured (one case only).

| # | Name | What it says | Where | Evidence |
|---|---|---|---|---|
| G1 | Pattern anatomy | "The consequences are the results and trade-offs of applying the pattern." Pattern = name, problem, solution, consequences. | §1.1 [L451]; p.3 | def |
| G2 | Record trade-offs with the design | "To reuse the design, we must also record the decisions, alternatives, and trade-offs that led to it." | §1.3 [L501] | opinion |
| G3 | Names as vocabulary | "Naming a pattern immediately increases our design vocabulary." | §1.1 [L451] | opinion |
| G4 | Inclusion rule for patterns | "We have included only designs that have been applied more than once in different systems." | Intro [L401] | opinion |
| G5 | Program to an interface | "Program to an interface, not an implementation." Commit variables to abstract-class types. | §Programming to an Interface [L701] | opinion |
| G6 | Favor composition | "Favor object composition over class inheritance." Authors say designers "overuse inheritance as a reuse technique". | §Inheritance vs composition [L751] | opinion |
| G7 | Inheritance breaks encapsulation | "The implementation of a subclass becomes so bound up with the implementation of its parent class that any change in the parent’s implementation will force the subclass to change." | [L701] | opinion (cites Snyder [Sny86]) |
| G8 | Inherit only from abstract classes | "One cure for this is to inherit only from abstract classes, since they usually provide little or no implementation." | [L701] | opinion |
| G9 | Delegation: use only when it simplifies | "Delegation is a good design choice only when it simplifies more than it complicates." Also: "Dynamic, highly parameterized software is harder to understand than more static software." | [L751] | opinion |
| G10 | Pick reuse mechanism by constraint | Inheritance (static, white-box), composition (dynamic, black-box), parameterized types (static) differ; "Which approach is best depends on your design and implementation constraints." | [L751]-[L801] | opinion |
| G11 | Run-time structure is designer-imposed | "The system’s run-time structure must be imposed more by the designer than the language." Aggregation (owned, same lifetime) vs acquaintance (looser, dynamic). | §Relating run-time and compile-time [L801] | opinion |
| G12 | Make variation points explicit | "Each design pattern lets some aspect of system structure vary independently of other aspects, thereby making a system more robust to a particular kind of change." | [L801] | opinion |
| G13 | Eight causes of redesign (checklist) | 1 explicit class name at creation; 2 hard-coded operation; 3 platform dependence; 4 representation dependence; 5 algorithm dependence; 6 tight coupling; 7 subclassing to extend; 8 cannot alter class. Each has a pattern list. | §Designing for Change [L801]-[L851]; p.24 | opinion |
| G14 | Extend by composing, not subclassing | "subclassing can lead to an explosion of classes, because you might have to introduce many new subclasses for even a simple extension." | [L851] | opinion |
| G15 | Priorities differ by software kind | Applications: internal reuse, maintainability. Toolkits: "Toolkit design is arguably harder than application design". Frameworks: "A framework designer gambles that one architecture will work for all applications in the domain." | §Application/Toolkits/Frameworks [L851]-[L901]; pp.25-26 | opinion |
| G16 | Framework inversion of control | "When you use a framework, you reuse the main body and write the code it calls." Applications become "particularly sensitive to changes in framework interfaces." | [L851]-[L901]; p.26-27 | opinion |
| G17 | Select a pattern by procedure | Seven approaches: read problem section §1.6; scan Intents; use relationship figure; study like-purpose chapters; examine causes of redesign; "Consider what should be variable in your design." | §1.7 [L901]; p.28 | proc |
| G18 | Apply a pattern by procedure | Seven steps: read once (focus Applicability, Consequences); study Structure/Participants/Collaborations; read Sample Code; "Choose names for pattern participants that are meaningful in the application context."; define operations (e.g. "Create-" prefix for factory methods); implement with Implementation hints. | §1.8 [L901]; p.29 | proc |
| G19 | Do not apply patterns indiscriminately | "Design patterns should not be applied indiscriminately." "A design pattern should only be applied when the flexibility it affords is actually needed." | §1.8 [L901]; p.29 | opinion |
| G20 | Indirection has a cost | "Often they achieve flexibility and variability by introducing additional levels of indirection, and that can complicate a design and/or cost you some performance." | §1.8 [L901] | opinion |
| G21 | Use Consequences to decide | "The Consequences sections are most helpful when evaluating a pattern’s benefits and liabilities." | §1.8 [L901] | proc |
| G22 | Catalog scope limit | Catalog has no patterns for concurrency, distributed or real-time programming, or domain-specific ones: "It doesn’t have any patterns dealing with concurrency or distributed programming or real-time programming." | Intro [L401] | opinion (scope statement) |
| G23 | Keep formatting algorithm out of structure | "Because formatting algorithms tend to be complex, it’s also desirable to keep them well-contained or—better yet—completely independent of the document structure." | Lexi §2.3 [L1001]; p.40 | ex |
| G24 | Uniform treatment of simple and complex parts | "Lexi should be able to treat simple and complex elements uniformly, thereby allowing arbitrarily complex documents." | Lexi §2.2 [L951]; p.35 | ex |
| G25 | Separate analysis from traversal | "But we get more flexibility and potential for reuse if we distinguish between the traversal and the actions performed during traversal." | Lexi §2.8 [L1401]; p.64 | ex |
| G26 | Avoid type tests in analysis | "The fundamental question with this approach is how the analysis object distinguishes different kinds of glyphs without resorting to type tests or downcasts." | Lexi §2.8 [L1401] | ex |
| G27 | Undo is conditional | "Sometimes undoability must be determined at run-time." A no-op command needs no undo entry: "If the net effect of executing a command was nothing, then there’s no need for a corresponding undo request." | Lexi §2.7 [L1301]; p.58 | ex |
| G28 | Decouple user operation from its UI | "we don’t want to associate a particular user operation with a particular user interface" | Lexi §2.7 [L1251]; p.58 | ex |
| G29 | Encapsulate the concept that varies | "The same thing we did for formatting and embellishment, namely, encapsulate the concept that varies." Applied to formatting, embellishments, look-and-feel, window system, requests, traversal, analysis. | Lexi §2.6 [L1201]; Discussion of Behavioral p.345 | ex, opinion |
| G30 | Transparent enclosure for add-ons | Embellishments as "single-child" enclosures with interfaces matching the component so clients need not know. "Clients generally can’t tell whether they’re dealing with the component or its enclosure". | Lexi §2.4 [L1051]; p.47 | ex |
| G31 | Creational seam: avoid naming concrete classes | "Specifying a class name when you create an object commits you to a particular implementation instead of a particular interface." | Designing for change, cause 1 [L801]; p.24 | opinion |
| G32 | Start with Factory Method | "Often, designs start out using Factory Method and evolve toward the other creational patterns as the designer discovers where more flexibility is needed." | Discussion of Creational p.135 | opinion |
| G33 | Creational patterns: cost of flexibility | "Designs that use Abstract Factory, Prototype, or Builder are even more flexible than those that use Factory Method, but they’re also more complex." | Discussion of Creational p.135 | opinion |
| G34 | Skip factory when class is fixed | Factory Method "isn’t necessary when the class that’s instantiated never changes or when instantiation takes place in an operation that subclasses can easily override". | Discussion of Creational p.135 | opinion |
| G35 | Factory Method: hook for subclasses | "Factory methods eliminate the need to bind application-specific classes into your code." Cost: "clients might have to subclass the Creator class just to create a particular ConcreteProduct object." | Factory Method p.107, Consequences | opinion |
| G36 | Factory Method: constructor trap | "Just be careful not to call factory methods in the Creator’s constructor—the factory method in the ConcreteCreator won’t be available yet." Fix: lazy initialization. | Factory Method p.107, Implementation 3 | opinion |
| G37 | Abstract Factory: product family consistency | Benefits: "It isolates concrete classes", "It makes exchanging product families easy", "It promotes consistency among products." | Abstract Factory p.87, Consequences | opinion |
| G38 | Abstract Factory: adding a product kind costs | "Supporting new kinds of products is difficult." Adding a product changes the factory interface and all subclasses. | Abstract Factory p.87, Consequences 4 | opinion |
| G39 | Factory as singleton, parameterized make | Factories "usually best implemented as a Singleton"; parameterized "Make" trades type safety: "This is the classic trade-off for a highly flexible and extensible interface." | Abstract Factory p.87, Implementation 1, 3 | opinion |
| G40 | Builder: step-by-step construction | "Unlike creational patterns that construct products in one shot, the Builder pattern constructs the product step by step under the director’s control." Vary representation by writing a new builder. | Builder p.97, Consequences 1, 3 | opinion, ex |
| G41 | Builder: no common product base | "In the common case, the products produced by the concrete builders differ so greatly in their representation that there is little to gain from giving different products a common parent class." | Builder p.97, Implementation 2 | opinion |
| G42 | Prototype: clone is the hard part | "The hardest part of the Prototype pattern is implementing the Clone operation correctly." Shallow vs deep copy: "Cloning forces you to decide what if anything will be shared." | Prototype p.117, Implementation 2 | opinion |
| G43 | Prototype: clone with initialization | Passing init params to Clone "precludes a uniform cloning interface"; use an Initialize op or setters after clone. | Prototype p.117, Implementation 3 | opinion |
| G44 | Prototype: add/remove products at run-time | "Prototypes let you incorporate a new concrete product class into a system simply by registering a prototypical instance with the client." Reduces subclassing. | Prototype p.117, Consequences 1, 4 | opinion |
| G45 | Singleton: controlled single instance | "Ensure a class only has one instance, and provide a global point of access to it." Protected constructor; subclass choice via registry. Prefer over global objects. | Singleton p.127 | opinion, ex |
| G46 | Singleton: static init pitfalls (C++) | Global singletons: no guarantee of one instance; may need values computed later; "C++ doesn’t define the order in which constructors for global objects are called across translation units". | Singleton p.127, Implementation 1 | opinion (cites [ES90]) |
| G47 | Adapter: interface mismatch fix | "Convert the interface of a class into another interface clients expect." Class adapter cannot adapt "a class and all its subclasses"; object adapter can. | Adapter p.139, Consequences | opinion |
| G48 | Adapter: narrow interface first | Find a “narrow” interface for Adaptee, "that is, the smallest subset of operations that lets us do the adaptation." | Adapter p.139, Implementation 2 | proc |
| G49 | Two-way adapter for both views | Two-way adapters "they’re useful when two different clients need to view an object differently." Multiple inheritance viable when interfaces differ. | Adapter p.139, Consequences 3 | ex |
| G50 | Bridge: separate abstraction from implementation up-front | "The Bridge pattern lets us maintain and enhance our logical windowing abstractions without touching window system-dependent code, and vice versa." Adapter fixes after design; "The Adapter pattern makes things work after they’re designed; Bridge makes them work before they are." | Bridge p.151; Discussion Structural p.219 | opinion, ex |
| G51 | Bridge: single implementor is valid | "In situations where there’s only one implementation, creating an abstract Implementor class isn’t necessary." Separation still helps binary compatibility. | Bridge p.151, Implementation 1 | opinion |
| G52 | Bridge vs multiple inheritance | "you can’t implement a true Bridge with multiple inheritance—at least not in C++." | Bridge p.151, Implementation 4 | opinion |
| G53 | Composite: uniform treatment | "Clients normally don’t know (and shouldn’t care) whether they’re dealing with a leaf or a composite component." | Composite p.163, Consequences | opinion |
| G54 | Composite: safety vs transparency for child ops | "The decision involves a trade-off between safety and transparency." Authors chose transparency; safe alternative is "GetComposite" query or dynamic_cast. | Composite p.163, Implementation 4 | opinion |
| G55 | Composite: default Add/Remove should fail | "Usually it’s better to make Add and Remove fail by default (perhaps by raising an exception) if the component isn’t allowed to have children or if the argument of Remove isn’t a child of the component, respectively." | Composite p.163, Implementation 4 | opinion |
| G56 | Composite: parent-link invariant | "With parent references, it’s essential to maintain the invariant that all children of a composite have as their parent the composite that in turn has them as children." Change parent only in Add/Remove. | Composite p.163, Implementation 1 | opinion |
| G57 | Composite: cache invalidation and deletion | Caching child info "works best when components know their parents"; "it’s usually best to make a Composite responsible for deleting its children when it’s destroyed." | Composite p.163, Implementation 7, 8 | opinion |
| G58 | Composite: tradeoff of over-generality | "The disadvantage of making it easy to add new components is that it makes it harder to restrict the components of a composite." Use run-time checks. | Composite p.163, Consequences 4 | opinion |
| G59 | Decorator: add responsibilities without subclass explosion | "Decorators provide a flexible alternative to subclassing for extending functionality." Pay-as-you-go: "an application needn’t pay for features it doesn’t use." | Decorator p.175, Consequences 1-2 | opinion |
| G60 | Decorator: identity caveat | "A decorator and its component aren’t identical." "you shouldn’t rely on object identity when you use decorators." | Decorator p.175, Consequences 3 | opinion |
| G61 | Decorator: many small objects | "Lots of little objects." Easy to customize by those who know them, "hard to learn and debug." | Decorator p.175, Consequences 4 | opinion |
| G62 | Decorator vs Strategy: skin vs guts | "A decorator lets you change the skin of an object; a strategy lets you change the guts." Choose Strategy when Component is "intrinsically heavyweight". | Decorator p.175, Implementation 4; Related p.175 | opinion |
| G63 | Decorator: keep Component light | Component should "focus on defining an interface, not on storing data," otherwise decorators become "too heavyweight to use in quantity." | Decorator p.175, Implementation 3 | opinion |
| G64 | Facade: simple default view | "A facade can provide a simple default view of the subsystem that is good enough for most clients." Subsystem classes stay reachable. | Facade p.185, Applicability; Consequences 3 | opinion |
| G65 | Facade: abstract facade for many impls | "making Facade an abstract class with concrete subclasses for different implementations of a subsystem" decouples clients from implementation. | Facade p.185, Implementation 1 | opinion |
| G66 | Facade: one per subsystem, often singleton | "Usually only one Facade object is required. Thus Facade objects are often Singletons." | Facade p.185, Related | opinion |
| G67 | Flyweight: intrinsic vs extrinsic state | "Intrinsic state is stored in the flyweight"; extrinsic state "can’t be shared. Client objects are responsible for passing extrinsic state to the flyweight when it needs it." | Flyweight p.195, Motivation | opinion, ex |
| G68 | Flyweight: apply only if all conditions hold | Apply when a large number of objects, storage cost high, most state can be made extrinsic, object identity not needed: "The application doesn’t depend on object identity." Reference counting or GC is needed unless "the number of flyweights is fixed and small". | Flyweight p.195, Applicability; Implementation 2 | opinion |
| G69 | Flyweight: measured saving (one system) | "In a typical case, a document containing 180,000 characters required allocation of only 480 character objects." Authors add "Measurements on Doc have shown that sharing flyweight characters is quite effective." | Flyweight p.195, Known Uses (p.205-206 per index) | data (1 system, cited by authors) |
| G70 | Proxy: four uses | Remote, virtual (create on demand), protection, smart reference (ref count, load-on-first-use, lock check). "a proxy provides the same interface as its subject." | Proxy p.207, Applicability; Related p.207 | opinion |
| G71 | Proxy: copy-on-write | "Copy-on-write can reduce the cost of copying heavyweight subjects significantly." Requires reference-counted subject. | Proxy p.207, Consequences | opinion |
| G72 | Proxy: operator overloading limit | "Overloading the member access operator isn’t a good solution for every kind of proxy." When the proxy must know which operation is called, implement each forwarding op. | Proxy p.207, Implementation 1 | opinion |
| G73 | Chain of Responsibility: receipt not guaranteed | "Receipt isn’t guaranteed. Since a request has no explicit receiver, there’s no guarantee it’ll be handled." | CoR p.223, Consequences 3 | opinion |
| G74 | CoR: reuse existing links | "Using existing links works well when the links support the chain you need." Else "you’ll have to define redundant links." | CoR p.223, Implementation 1 | opinion |
| G75 | CoR: request representation trade-off | Hard-coded op (safe, fixed set) vs request code (open, unsafe) vs request objects (typed, subclass per kind). | CoR p.223, Implementation 3 | opinion |
| G76 | Command: callbacks as objects | "Commands are an object-oriented replacement for callbacks." Lets you queue, log, or undo requests. | Command p.233, Applicability | opinion |
| G77 | Command: one-level then history undo | "To support one level of undo, an application needs to store only the command that was executed last." Multi-level needs a history list. | Command p.233, Implementation 2 | opinion |
| G78 | Command: copy when state varies | "An undoable command might have to be copied before it can be placed on the history list." Commands "act as prototypes". | Command p.233, Implementation 2 | opinion |
| G79 | Command: avoid error accumulation in undo | "Errors can accumulate as commands are executed, unexecuted, and reexecuted repeatedly"; store more state or use Memento. | Command p.233, Implementation 3 | opinion |
| G80 | Macro command: reverse order undo | "its subcommands must be unexecuted in reverse order relative to Execute" | Command p.233, Sample Code | ex, checkable |
| G81 | Interpreter: only for simple grammars | Interpreter "works best when" "the grammar is simple". "Tools such as parser generators are a better alternative in such cases." | Interpreter p.243, Applicability | opinion |
| G82 | Interpreter: efficiency caveat | "The most efficient interpreters are usually not implemented by interpreting parse trees directly"; translate to another form first. | Interpreter p.243, Applicability | opinion |
| G83 | Interpreter: move ops to a visitor | If many interpreters are needed, put Interpret in a separate visitor object rather than in the expression classes. | Interpreter p.243, Implementation 2 | opinion |
| G84 | Iterator: hide structure, many traversals | "Provide a way to access the elements of an aggregate object sequentially without exposing its underlying representation." Multiple pending traversals possible. | Iterator p.257, Motivation, Consequences | opinion |
| G85 | Iterator: external vs internal | "External iterators are more flexible than internal iterators." Internal ones "are easier to use, because they define the iteration logic for you." | Iterator p.257, Implementation 1 | opinion |
| G86 | Iterator: robust under mutation | "A robust iterator ensures that insertions and removals won’t interfere with traversal, and it does it without copying the aggregate." | Iterator p.257, Implementation 3 | opinion, exp (cites Kofler, Murray) |
| G87 | Iterator: null iterator for leaves | "NullIterator can make traversing tree-structured aggregates (like Composites) easier." Leaves return an always-done iterator. | Iterator p.257, Implementation 8 | opinion |
| G88 | Iterator: cleanup of heap iterators | "Polymorphic iterators have their cost." The client must delete them; use a stack proxy (RAII) so cleanup happens on exceptions. | Iterator p.257, Implementation 1, 5 | opinion, ex |
| G89 | Iterator: composites need cursor or internal | External iterator over recursive structure "has to store a path"; "Sometimes it’s easier just to use an internal iterator." | Iterator p.257, Implementation 7 | opinion |
| G90 | Mediator: centralize many-to-many | "Mediator promotes loose coupling by keeping objects from referring to each other explicitly." Replaces many-to-many with one-to-many. | Mediator p.273, Consequences 3 | opinion |
| G91 | Mediator: central control is the liability | "It centralizes control. The Mediator pattern trades complexity of interaction for complexity in the mediator." Mediator may become "the mediator itself a monolith that’s hard to maintain". | Mediator p.273, Consequences 5 | opinion |
| G92 | Mediator: limits subclassing | Behavior localized in a mediator; "Changing this behavior requires subclassing Mediator only; Colleague classes can be reused as is." | Mediator p.273, Consequences 1 | opinion |
| G93 | Mediator: when-not | Mediator "is similar to Facade", but a facade "doesn’t define new functionality"; Mediator adds the coordination itself. | Facade p.185, Related; Mediator p.273 | opinion |
| G94 | Memento: encapsulated snapshot | "Without violating encapsulation, capture and externalize an object’s internal state so that the object can be restored to this state later." Caretaker "never operates on or examines the contents of a memento." | Memento p.283, Participants | opinion |
| G95 | Memento: two interfaces | "Mementos have effectively two interfaces." Only the originator should see the wide one. | Memento p.283, Participants | opinion |
| G96 | Memento: costs | "Using mementos might be expensive." "Hidden costs in caring for mementos": caretaker cannot see memento size. | Memento p.283, Consequences 3, 5 | opinion |
| G97 | Memento: store increments | "When mementos get created and passed back to their originator in a predictable sequence, then Memento can save just the incremental change." | Memento p.283, Implementation 2 | opinion, ex |
| G98 | Observer: one-to-many notify | "Define a one-to-many dependency between objects so that when one object changes state, all its dependents are notified and updated automatically." | Observer p.293, Intent | opinion |
| G99 | Observer: unexpected update cascade | "Unexpected updates. ... A seemingly innocuous operation on the subject may cause a cascade of updates to observers and their dependent objects." Simple update protocol gives no change details. | Observer p.293, Consequences 3 | opinion |
| G100 | Observer: who calls Notify | Option (a) setters notify: "clients don’t have to remember" but consecutive ops cause repeated updates. Option (b) clients notify: batch changes but "clients might forget to call Notify." | Observer p.293, Implementation 3 | opinion |
| G101 | Observer: notify only self-consistent state | "It’s important to make sure Subject state is self-consistent before calling Notify." Fix: send notify from a template method as its last step. | Observer p.293, Implementation 5 | opinion |
| G102 | Observer: dangling refs on delete | "Deleting a subject should not produce dangling references in its observers." Subject notifies observers as it is deleted. | Observer p.293, Implementation 4 | opinion |
| G103 | Observer: push vs pull | Push: "the subject sends observers detailed information"; pull: "the subject sends nothing but the most minimal notification". Pull "emphasizes the subject’s ignorance of its observers". | Observer p.293, Implementation 6 | opinion |
| G104 | Observer: batch via ChangeManager | Use a ChangeManager "to minimize the work required to make observers reflect a change"; DAG manager avoids redundant updates when an observer watches several subjects. | Observer p.293, Implementation 8 | opinion |
| G105 | State: use when behavior branches on state | Use when "Operations have large, multipart conditional statements that depend on the object’s state." Each branch goes in a state class. | State p.305, Applicability | opinion |
| G106 | State: who decides transitions | "It is generally more flexible and appropriate ... to let the State subclasses themselves specify their successor state." Costs: "one State subclass will have knowledge of at least one other." | State p.305, Implementation 1 | opinion |
| G107 | State: table alternative | Tables make transitions data-changeable and regular, but "A table look-up is often less efficient than a (virtual) function call." Actions are hard to add. | State p.305, Implementation 2 | opinion |
| G108 | State: share stateless states | "If State objects have no instance variables ... then contexts can share a State object." | State p.305, Consequences 3 | opinion |
| G109 | State: atomic transitions | "state transitions are atomic from the Context’s perspective". | State p.305, Consequences 2 | opinion |
| G110 | Strategy: family of interchangeable algorithms | "Define a family of algorithms, encapsulate each one, and make them interchangeable." Use when "many related classes differ only in their behavior." | Strategy p.315, Intent, Applicability | opinion |
| G111 | Strategy: remove conditionals | "Code containing many conditional statements often indicates the need to apply the Strategy pattern." | Strategy p.315, Consequences 3 | opinion |
| G112 | Strategy: interface design decides success | "The key to applying the Strategy pattern is designing interfaces for the strategy and its context that are general enough to support a range of algorithms." | Lexi §2.3 [L1051]; Strategy p.315 Consequences | ex, opinion |
| G113 | Strategy: clients must know variants | "Clients must be aware of different Strategies." Use only "when the variation in behavior is relevant to clients." Also: "Strategies increase the number of objects"; share stateless ones. | Strategy p.315, Consequences 5-7 | opinion |
| G114 | Strategy: optional strategy default | Context may treat a missing Strategy as default: "clients don’t have to deal with Strategy objects at all unless they don’t like the default behavior." | Strategy p.315, Implementation 3 | opinion |
| G115 | Template Method: fix the skeleton, vary steps | "Define the skeleton of an algorithm in an operation, deferring some steps to subclasses." Use "to implement the invariant parts of an algorithm once." | Template Method p.325, Applicability | opinion |
| G116 | Template Method: hooks vs abstract ops documented | "It’s important for template methods to specify which operations are hooks (may be overridden) and which are abstract operations (must be overridden)." | Template Method p.325, Consequences | opinion, proc |
| G117 | Template Method: inverted control | "Don’t call us, we’ll call you": parent calls subclass operations. | Template Method p.325, Consequences | opinion |
| G118 | Template Method: minimize overrides | "An important goal in designing template methods is to minimize the number of primitive operations that a subclass must override." | Template Method p.325, Implementation 2 | opinion |
| G119 | Template Method: enforce invariant (worked) | NeXT View: clients always call Display; subclasses override DoDisplay; SetFocus/ResetFocus bracket the drawing state. | Template Method p.325, Sample Code | ex |
| G120 | Visitor: new operation without touching classes | "Visitor lets you define a new operation without changing the classes of the elements on which it operates." | Visitor p.331, Intent | opinion |
| G121 | Visitor: suitability test | "Which class hierarchies change most often?" Visitor "is most suitable when you want to be able to do a variety of different things to objects that have a stable class structure." | Lexi §2.8 [L1451]; Visitor p.331 | opinion |
| G122 | Visitor: element classes are costly to add | "Adding new ConcreteElement classes is hard." Each new element adds an abstract op to every visitor. | Visitor p.331, Consequences 3 | opinion |
| G123 | Visitor: breaks encapsulation | Visitor "often forces you to provide public operations that access an element’s internal state, which may compromise its encapsulation." | Visitor p.331, Consequences 6 | opinion |
| G124 | Visitor: traversal placement | Traversal can sit in the structure, in the visitor, or in an iterator; putting it in the visitor means "you’ll end up duplicating the traversal code" in each visitor. | Visitor p.331, Implementation 2 | opinion |
| G125 | Visitor across unrelated classes | Visitors "can visit objects that don’t have a common parent class", unlike iterators. | Visitor p.331, Consequences 4 | opinion |
| G126 | Encapsulate variation in one object | "When an aspect of a program changes frequently, these patterns define an object that encapsulates that aspect." Strategy, State, Mediator, Iterator. | Discussion of Behavioral p.345 | opinion |
| G127 | Mediator vs Observer: where logic lives | "We’ve found it easier to make reusable Observers and Subjects than to make reusable Mediators." "it’s easier to understand the flow of communication in Mediator than in Observer." | Discussion of Behavioral p.345 | exp, opinion |
| G128 | Choosing a decoupling mechanism | Command: sender-receiver binding object. Observer: "best for decoupling objects when there are data dependencies between them." Chain of Responsibility: "a good way ... if the chain is already part of the system’s structure". | Discussion of Behavioral p.345 | opinion |
| G129 | Behavioral patterns compose | Chain can use Template Method and Command; a visitor can apply an operation to each element of an aggregate; "Composition at the pattern level rather than the class or object levels" gives synergy. | Discussion of Behavioral p.345; Ch.5 summary | opinion |
| G130 | Creational: encapsulate creation knowledge | "they all encapsulate knowledge about which concrete classes the system uses." Configure statically or dynamically. | Ch.3 intro [L1501]; creational p.81 | opinion |
| G131 | Structural: compose objects at run-time | "The added flexibility of object composition comes from the ability to change the composition at run-time, which is impossible with static class composition." | Ch.4 intro p.137 | opinion |
| G132 | Decorator vs Composite vs Proxy by intent | Composite: uniform treatment, not embellishment. Decorator: add responsibilities without subclassing. Proxy: stand-in, "the subject defines the key functionality, and the proxy provides (or refuses) access to it." | Discussion of Structural p.219 | opinion |
| G133 | Adapter vs Facade | A facade is not just an adapter to other objects: "a facade defines a new interface, whereas an adapter reuses an old interface." | Discussion of Structural p.219 | opinion |
| G134 | Document patterns to aid understanding | "describing a system in terms of the design patterns that it uses will make it a lot easier to understand." Pattern names replace long descriptions. | Ch.6.1 "A Documentation and Learning Aid", p.352 | opinion |
| G135 | Patterns as refactoring targets | "Design patterns thus provide targets for your refactorings." Consolidation phase: "black-box reuse replaces white-box reuse." Warns of classes that "will no longer match any problem domain". | Ch.6.1 "A Target for Refactoring", p.353 | opinion |
| G136 | Analysis model is not the design | "A flexible and reusable design will contain objects that aren’t in the analysis model." Use patterns to move from analysis to implementation model. | Ch.6.1 "An Adjunct to Existing Methods", p.353 | opinion |
| G137 | Start from simplest common patterns | Newcomers start with Abstract Factory, Adapter, Composite, Decorator, Factory Method, Observer, Strategy, Template Method (list). | Guide to Readers [L401] | proc |
| G138 | Critical consumer / record your own patterns | "Second, be a critical consumer." "Third, look for patterns you use, and write them down." | Ch.6.4 "An Invitation", p.358 | opinion |


## 4. Raw candidate ideas

Forms: S = skill (on-demand procedure), R = rule (always-on constraint), A = agent (separate role or fresh context). "Use when" is the trigger. No check against existing config (done later).

1. S: Pattern-fit gate. Before adding an abstraction, state the variation it covers and the Consequences/liabilities; decline if no variation is needed. Use when: a PR adds a pattern, interface, factory or hierarchy. Rows: G16-G21, G19, G20.
2. R: Interface at seams. Variables and parameters typed to abstract types; concrete classes named only where objects are created. Use when: always. Rows: G5, G31.
3. R: Composition default. Prefer composition; inherit only from abstract classes or to share an interface. Use when: writing a class that extends another for reuse. Rows: G6-G8, G14.
4. S: Redesign-cause scan. Walk the 8 causes (G13) against a module that must change; output a table cause -> pattern -> decision. Use when: a module is expected to change along a named axis, or a change touches many classes.
5. A: Redesign-cause reviewer (fresh context). Reads a diff and flags: hard-coded concrete class, hard-coded operation, platform call sites, leaked representation, embedded algorithm, cross-module coupling, subclass explosion. Use when: reviewing PRs that add subclasses or large conditionals. Rows: G13, G21.
6. S: Conditional-to-strategy/state. When a type or status switch recurs in several methods, extract it. Strategy for interchangeable algorithms (G111, G112, G113); State for per-state behavior with transitions (G105, G106, G108). Checkable: count the number of switch sites before and after.
7. S: State-machine extraction with transition ownership. Decide if transitions live in the context or in state classes; make state objects stateless when possible. Use when: an enum drives behavior in 3+ methods. Rows: G105-G109.
8. S: Undo/redo design. Command with execute/unexecute, a history list, run-time reversibility check, and copies where state varies; include reverse-order rule for macros. Use when: adding undo, redo, or action logs. Rows: G27, G76-G80.
9. R: Notify after consistent state. Observers fire only after the subject's state is complete; notification sits last in a template method. Use when: adding event or listener code. Rows: G98-G102.
10. S: Notification audit. Lists each notify call, its trigger (setter vs caller), push vs pull payload, and observers' stale-state risk; suggests batching (ChangeManager) when a change fans out. Use when: an observer change causes cascades or duplicate updates. Rows: G99, G100, G103, G104.
11. R: No mutation during iteration. Use iterators that tolerate insert/remove, or copy first; keep traversal and per-node action separate. Use when: code mutates a collection it is iterating. Rows: G84-G86, G25.
12. S: Traversal split. Separate traversal (iterator) from analysis (visitor); visitor only for stable element classes. Use when: adding a new analysis over a structure that changes rarely. Rows: G25, G120-G125.
13. S: Visitor fit test. Decide visitor vs methods-on-classes by how often element classes vs operations change. Use when: an operation must be added across an AST or object tree. Rows: G121, G122.
14. S: Template-method contract. Mark each abstract op as must-override vs hook; keep primitive count low; document invariants enforced by the base class. Use when: adding an abstract base class with overridable steps. Rows: G115-G119.
15. S: Creation-seam ladder. Escalate creation patterns only when needed: plain constructor, then Factory Method, then Abstract Factory, then Builder/Prototype. Use when: code must vary the class of created objects by config or platform. Rows: G32-G35, G37-G39, G40, G42.
16. R: Explicit copy semantics. Any clone/copy states shallow or deep per member, and the init path after cloning. Use when: implementing copy for an object graph. Rows: G42, G43.
17. S: Adapter/Bridge chooser. Adapter for an incompatible existing class (narrow interface first, G48; two-way if both sides need views, G49); Bridge when two dimensions vary and the design is still open (G50-G52). Use when: integrating a library or planning a multi-platform module.
18. S: Tree child-management decision. Choose safety vs transparency for child Add/Remove; default-fail; parent-link invariant; cache invalidation; ownership of children. Use when: designing an AST, UI tree, or part-whole model. Rows: G53-G58.
19. S: Behavior-add decision (decorator vs strategy). Decide whether the add-on is an outer wrapper (Decorator; keep Component light) or inner strategy (heavyweight Component). Use when: adding borders, logging, retries or validators to existing objects. Rows: G59-G63.
20. R: Identity caveat. Do not compare decorated objects by identity. Use when: writing code that compares or caches object identity across wrappers. Row: G60.
21. S: Facade entry point. One public facade per subsystem; keep subsystem classes reachable; facade optional to customize. Use when: a subsystem has many public classes used by few clients or is layered. Rows: G64-G66.
22. S: Sharing check (flyweight). Before sharing objects, check: count large, state extrinsic, identity not needed, lifetime of shared pool. Use when: memory pressure from many small identical objects. Rows: G67-G69 (note G69 is one measured system).
23. R: Mediator size watch. When one object coordinates many collaborators, cap its size and split it when its dispatch logic grows. Use when: a coordinator passes messages among 3+ components. Rows: G90-G92.
24. S: Mediator-vs-observer choice. Observer for data dependencies (one-to-many, reusable parts); Mediator when the flow must be visible in one place. Use when: components talk to each other in many-to-many ways. Rows: G127, G128.
25. S: Interpreter gate. Use only for a small grammar with many evaluations and a stable AST; else parser generator; move extra operations to visitors. Use when: writing a rule language or DSL. Rows: G81-G83.
26. S: Chain-of-responsibility check. Chain only if the structure already links handlers; always end the chain with a default handler because receipt is not guaranteed. Use when: adding event, help or request fallbacks. Rows: G73-G75.
27. A: Refactoring-target scout. Reads a grown class and reports unrelated operation clusters and class hierarchies that no longer match the domain; proposes composition splits. Use when: a file has many unrelated methods, or a hierarchy has grown by subclass only. Rows: G11, G15, G135.
28. S: Pattern-annotated review. A PR that adds a pattern states Intent, Applicability and Consequences in its description, and names participants with domain names. Use when: a PR introduces a catalog pattern. Rows: G18, G21, G134.
29. S: Pattern selection by variation. Ask "what should be variable?" and map to a pattern via Table 1.2 and the seven selection approaches. Use when: stuck choosing a design. Rows: G17.
30. R: Pattern-use bar. Introduce a pattern only when a second variation is planned or present (apply in more than one system). Always-on. Rows: G4, G19.

## 5. Side questions Q1-Q8

- Q1 Meyer OOSC (design by contract): not in this book. Only a Meyer citation: "Meyer’s “Marriage of Convenience” [Mey88] is a form of class adapter." (Adapter, Known Uses, p.149 per index). No pre/postconditions or invariants.
- Q2 Fowler Refactoring, rule of three: not in this book. Nearest: "This is a good example of “refactoring to generalize” as described by Opdyke and Johnson [OJ93]." (Template Method Applicability, p.325, [L1951]-region). No rule-of-three wording.
- Q3 Beck TDD, Freeman & Pryce GOOS: not in this book.
- Q4 Jacobson 1992, Cockburn, Use-Case 2.0, Cohn: not in this book on intent handover. Only use: interaction diagrams "are taken from Objectory [JCJO92]" (Appendix B, p.363 per index); not use cases or goal levels.
- Q5 McConnell Code Complete (estimation, defect data): not in this book.
- Q6 Essence alpha states: not in this book.
- Q7 Bass et al. SAiP, ATAM: not in this book.
- Q8 Kleppmann DDIA, Newman (event sourcing, idempotency, back pressure, circuit breakers): not in this book. Nearest only: "support logging changes so that they can be reapplied in case of a system crash." (Command Applicability, p.233-234). No event sourcing, idempotency, back pressure or circuit breaker.

## 6. Chapter map

- Front matter (Foreword, Preface, Guide to Readers, catalog list): G22, G137 (scope; reading order).
- Ch.1 Introduction (pp.1-29): G1-G22, G31 (anatomy, interfaces, composition, causes of redesign, frameworks, selection and use procedures, anti-overuse, scope).
- Ch.2 Lexi case study (pp.33-75): G23-G30 (structure, formatting strategy, decorator, abstract factory, bridge, command undo, iterator, visitor as worked examples).
- Ch.3 Creational (pp.81-135): G32-G46, G130 (factory method, abstract factory, builder, prototype, singleton, discussion).
- Ch.4 Structural (pp.137-219): G47-G72, G131-G133 (adapter, bridge, composite, decorator, facade, flyweight, proxy, discussion).
- Ch.5 Behavioral (pp.221-345): G73-G129 (chain, command, interpreter, iterator, mediator, memento, observer, state, strategy, template method, visitor, discussion).
- Ch.6 Conclusion (pp.351-358): G134-G138 (vocabulary, documentation, adjunct to methods, refactoring target, Alexander comparison, invitation).
- App. A Glossary (p.359): nothing actionable (definitions only; used as vocabulary).
- App. B Notation (p.363): nothing actionable (OMT notation; interaction diagrams).
- App. C Foundation classes (pp.369-374): nothing actionable (sample List/Iterator/Point/Rect code).
- Bibliography and Index: nothing actionable (references and locators; index used for printed-page checks only).


Deviations and limits: printed page numbers in Ch.3-6 are pattern start pages from the catalog, not per-guideline pages. [Lnnn] anchors do not exist after L1951. INDEX.md "Main points" check not done (not in this task's section list).
