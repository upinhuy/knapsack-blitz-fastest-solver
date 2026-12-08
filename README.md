# 0/1 Knapsack Blitz — Fastest Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/upinhuy/knapsack-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/upinhuy/knapsack-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in Python 3.13 (standard library only),
built for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
"0/1 Knapsack Blitz: Fastest Solver Wins": pass every hidden case, then
win on least CPU time.

It reads the batch in `/input/<id>.in` and writes one maximum total
value per case to `/output/<id>.out`, picking the method by case shape:

- everything fits → C-speed sums;
- tiny capacity, many items → group by weight, keep only the best
  values per weight, exact bounded transition over their prefixes;
- tiny capacity, few items → plain descending DP;
- otherwise → a Pareto frontier of nondominated (weight, value) pairs
  encoded as single integers (merging is a C sort), heaviest items
  first to keep the frontier sparse, switching to a capacity DP seeded
  from the frontier if it grows large.

New to make.fun? Join with referral code `hv9zk8y5`:
https://make.fun/r/hv9zk8y5
