# A real case: three flaws a checker should have caught

This is from one of our own posts (Dec 2026), which we have since withdrawn. It reported how often three models chose a given option, "24 prompts per model", with 95% intervals:

| Model | Rate posted | Interval posted |
|---|---|---|
| model 1 | 0.59 | (not quoted here) |
| model 2 | 0.36 | 0.30 to 0.42 |
| model 3 | 0.56 | 0.27 to 0.82 |

What is wrong, all checkable with arithmetic:

1. **Rates that can't come from 24 trials.** With 24 picks the rate must be k/24. The nearest values are 14/24 = 0.583, 9/24 = 0.375 and 13/24 = 0.542, so 0.59, 0.36 and 0.56 can't be single picks per prompt. Either there were several samples per prompt (then n isn't 24) or the numbers were miscopied.
2. **An interval too narrow for n.** A 95% Wilson interval for 9 of 24 is about 0.21 to 0.57. The posted 0.30 to 0.42 is far narrower than 24 trials can support.
3. **An interval too wide for n.** For 13 of 24 the Wilson interval is about 0.35 to 0.72. The posted 0.27 to 0.82 is wider, so it can't be the same method on the same n.

The post went out with all three. They were found a day later by a number-audit script that tested each rate against k/n. Pair P04 in set A is built from this pattern.

Wilson interval used here: center (p + z²/2n)/(1 + z²/n), half-width z·sqrt(p(1-p)/n + z²/4n²)/(1 + z²/n), z = 1.96.
