The benchmark is finished: 72 runs across 4 arms, 18 runs per arm.

**Quality:** Answer quality was flat across all arms, from 0.898 to 0.918. With n=18 per arm, those differences are noise, so I wouldn't read anything into the ordering.

**Cost:** Graphify cut cost by 21% at equal quality. That is the one clear result.

**zvec-grep:** The agent called it only 4 times in 18 runs, so it almost never reached for it. That limits what the benchmark can say about its value.

**Combined:** Running both tools together was worse than running either alone.

Graphify is the one tool with a measurable benefit, and it's a cost saving rather than a quality gain. The zvec-grep result is weak because it was so rarely used. To test it properly, I'd need to change how it's exposed or prompted so the agent calls it more often.
