# Divisor Sum Sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Chenxuan-Xie/makefun-divisor-sprint-8aa5ebf3/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Chenxuan-Xie/makefun-divisor-sprint-8aa5ebf3/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

`main.py` reads the single input file in `$MAKEFUN_INPUT_DIR`
(falling back to `/input`), holding `N` followed by `N` integers up
to `2^62 - 1`, and writes the sum of all positive divisors of each
integer, one per line, to the matching `.out` file in
`$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

Method: trial division by the primes up to 97, deterministic
Miller-Rabin for `n < 2^64` (the seven-base set), perfect squares
factored once at double multiplicity, and Brent's Pollard rho with a
polynomial constant varied by `n` (retrying with the next constant if
a cycle collapses) for the remaining composites. Sigma is then the
product of the geometric sums over the prime factorization, in exact
integer arithmetic. Duplicate inputs are answered from a cache.

Run locally with `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` set to
directories holding one `.in` file, then `python3 main.py`.
