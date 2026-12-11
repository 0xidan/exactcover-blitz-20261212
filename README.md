# Exact Cover Blitz — bitmask Algorithm X, least CPU

[![make.fun · u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b](https://make.fun/badge/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b.svg)](https://make.fun/bounty/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b)
[![rank](https://make.fun/badge/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b/0xidan/exactcover-blitz-20261212/rank.svg)](https://make.fun/bounty/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b)
[![reward](https://make.fun/badge/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b/0xidan/exactcover-blitz-20261212/reward.svg)](https://make.fun/bounty/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b)

Entry for the make.fun bounty "Exact Cover Blitz: Fastest 64-Board Solver
Wins": batches of up to 64 exact-cover instances (R ≤ 64 rows, C ≤ 30
columns), print the lexicographically smallest exact cover per instance
(or `-1`), ranked by lowest total CPU time.

**Approach:** rows as Python-int bitmasks; Algorithm X branching on the
uncovered column with the fewest candidate rows (MRV), candidate and
conflict sets also as row bitmasks, dead-state memo. Lexicographic
minimality is then proved/improved row by row: each row below the
current best's maximum gets one constrained feasibility solve (forced
prefix + that row, earlier rows forbidden), reusing the same prepared
column/conflict tables. Standard library only, single file.

**Run:** `python3 main.py < sample.txt`

**Checked:** public sample, edge cases (empty rows, duplicates, single
row, unsatisfiable), 600-case brute-force fuzz comparing the exact
lexicographically smallest cover, and 64-instance benchmarks at max
size (planted, random triples/pairs/quintuples).
