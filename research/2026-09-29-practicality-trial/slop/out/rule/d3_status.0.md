Benchmark done: 72 runs, 4 arms, 18/arm.

- **Quality:** flat across arms (0.898–0.918). n=18/arm → noise; ignore ordering.
- **Cost:** Graphify −21% at equal quality. Only clear result.
- **zvec-grep:** called 4 times in 18 runs. Agent rarely used it → benchmark says little about its value.
- **Combined:** both tools together worse than either alone.

Takeaway: Graphify is the only tool with measurable benefit, a cost saving, not a quality gain. zvec-grep result weak due to low usage. Proper test needs changed exposure/prompting so it's called more often.
