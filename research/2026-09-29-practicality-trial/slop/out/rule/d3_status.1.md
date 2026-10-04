Benchmark done: 72 runs, 4 arms, 18/arm.

- **Quality:** flat across arms, 0.898–0.918. n=18/arm → noise. Ignore ordering.
- **Cost:** Graphify −21% at equal quality. Only clear result.
- **zvec-grep:** called 4 times in 18 runs. Agent almost never used it → benchmark says little about its value.
- **Combined:** both tools together worse than either alone.

**Takeaway:** Graphify = only measurable benefit, cost saving not quality gain. zvec-grep result weak due to low usage. Proper test needs different exposure/prompting so it gets called more.
