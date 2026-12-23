# Progress

The AI agent updates this at the end of each session. Read it first.

**Current stage:** 1, Data engine
**Current exercise:** 03

## Where things stand

- Learned from the data: timestamps reset to 0 when a new episode starts.
- Finished 01. `find_time_gaps` has 5 passing tests, including one for `fps=0`.
- Can explain the 1.5 limit: 1.0 is too tight, 2.0 can miss one lost frame.
- Noticed that lost frames at the start of an episode need the episode number.
  That comes in 04 and 05.
- From 02 on, each exercise gets its own branch and is merged with a PR.
- Finished 02. `count_missing_frames` rounds each step, and never counts a pair
  as less than 0 lost, so a duplicate frame cannot hide a lost one.
- Next: merge the PR for 02, then start 03 on a new branch from `dev`.

## Review list

Rewrite these from memory when they are due. A clean rewrite means no hints.
Review after 3 days, then 7, then 21. After three clean rewrites, remove the row.

| Function | Next review | Clean rewrites |
|---|---|---|
| `find_time_gaps` | 2026-12-26 | 0 |
| `count_missing_frames` | 2026-12-26 | 0 |

## Session log

| Date | Exercise | Finished? | Highest hint used (0-5) | What was hard, in one line |
|---|---|---|---|---|
| 2026-12-23 | 01 | Yes | 3 | Testing that a function raises an error |
| 2026-12-23 | 02 | Yes | 4 | Testing for an error, and doing the math on one pair at a time |
