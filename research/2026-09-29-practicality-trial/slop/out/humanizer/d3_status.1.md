The benchmark is finished: 72 runs across 4 arms, 18 per arm.

Answer quality was flat across all arms, from 0.898 to 0.918. With 18 runs per arm those differences are noise, so I wouldn't read anything into the ordering.

Graphify cut cost by 21% at equal quality, which is the one clear result. It's the only tool with a measurable benefit, and the benefit is a cost saving, not a quality gain.

zvec-grep was called only 4 times in 18 runs, so the agent almost never reached for it, and the benchmark can't say much about its value. Testing it properly would mean changing how it's exposed or prompted so it gets called more often.

Running both tools together was worse than running either alone.
