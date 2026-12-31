# Progress

The AI agent updates this at the end of each session. Read it first.

**Current stage:** 1, Data engine
**Current exercise:** 08

## Where things stand

- Learned from the data: timestamps reset to 0 when a new episode starts.
- Finished 01. `find_time_gaps` has 5 passing tests, including one for `fps=0`.
- Can explain the 1.5 limit: 1.0 is too tight, 2.0 can miss one lost frame.
- Noticed that lost frames at the start of an episode need the episode number.
  That comes in 04 and 05.
- From 02 on, each exercise gets its own branch and is merged with a PR.
- Finished 02. `count_missing_frames` rounds each step, and never counts a pair
  as less than 0 lost, so a duplicate frame cannot hide a lost one.
- Finished 03. `find_frozen_runs` has 4 passing tests. Can explain why the last
  stretch needs its own check after the loop.
- Knows a frozen value can also be a robot standing still on purpose. Comparing
  with the target position could tell the two apart.
- Small leftover in 03: docstring step 3 reads as if `start` only resets when
  the stretch was long enough. It resets on every change.
- Finished 04. `split_episodes` has 5 passing tests. It raises an error when an
  episode number comes back later, so no rows are silently lost.
- Can explain why `start = i + 1` keeps two episodes from sharing a row.
- Knows `split_episodes` does not warn about a missing episode number. That
  would be a separate check.
- Finished 05. `find_bad_starts` has 7 passing tests. The first 5 were written
  before the code. It reuses `split_episodes` and raises an error when the lengths differ.
- Can explain the half frame threshold: a full frame misses one lost frame.
- Chose to make `fps` required, because a default of 10 hid a lost frame at 30 fps.
- Knows `find_bad_starts` cannot see an episode that lost all of its frames.
- Started 06 on branch `exercise-06-load-recording`. `load_columns` has 5 passing
  tests, written before the code, and it reads the real PushT file (25,650 rows).
- It reads the schema first, so a wrong path or column name fails before any data
  is loaded. Removed a special case for empty `names` because it was not needed.
- Finished 06. `scripts/check_pusht.py` runs four checks on all 206 PushT episodes.
  It found 0 bad starts, 0 time gaps, 0 missing frames and 0 frozen runs (limit 10).
- The script names the episode and the file rows of each problem. Tested by breaking
  the data in memory: a freeze, 2 lost frames and a lost first frame were all found.
- Can explain that a slice row becomes a file row with `start + i`, and that a gap
  index is the first row after the lost frames.
- The notes for 06 are in a paper notebook, not in `NOTES.md`. The agent has not
  seen them.
- The owner reports that the three open `load_columns` questions were answered on
  2026-12-30, along with a clean `count_missing_frames` rewrite. The agent has no
  record of the answers.
- Finished 07 on branch `exercise-07-out-of-range`. `find_out_of_range` has 8 passing
  tests, written before the code. The `nan` test was added after a hint.
- Can explain how `any` stops at the first bad value, so an index is saved only once.
  Knew which test fails with `val < low or val > high`, but needed the reason explained:
  every comparison with `nan` is False.
- Knows it can mislead without an error: swapped or `nan` limits flag every point, and
  empty points look fine.
- PushT limits are 0 and 512, from the environment source code, not from the data. Limits
  copied from the data can never flag anything. The real file has 0 points out of range.
- Small leftover in 07: the docstring does not say that `nan` is flagged.
- `find_out_of_range` is not in `scripts/check_pusht.py` yet.
- Next: start 08 on a new branch. `find_frozen_runs` and `split_episodes` are due.

## Review list

Rewrite these from memory when they are due. A clean rewrite means no hints.
Review after 3 days, then 7, then 21. After three clean rewrites, remove the row.

| Function | Next review | Clean rewrites |
|---|---|---|
| `find_time_gaps` | 2027-01-04 | 1 |
| `count_missing_frames` | 2027-01-06 | 1 |
| `find_frozen_runs` | 2026-12-31 | 0 |
| `split_episodes` | 2026-12-31 | 0 |
| `find_bad_starts` | 2027-01-01 | 0 |
| `load_columns` | 2027-01-02 | 0 |
| `find_out_of_range` | 2027-01-03 | 0 |

## Session log

| Date | Exercise | Finished? | Highest hint used (0-5) | What was hard, in one line |
|---|---|---|---|---|
| 2026-12-23 | 01 | Yes | 3 | Testing that a function raises an error |
| 2026-12-23 | 02 | Yes | 4 | Testing for an error, and doing the math on one pair at a time |
| 2026-12-28 | 03 | Yes | 4 | Saving a stretch before moving on, and only if it is long enough |
| 2026-12-28 | 04 | Yes | 4 | Handling an empty list, and testing both places that raise the error |
| 2026-12-29 | 05 | Yes | 3 | Telling the episode number apart from its start row |
| 2026-12-30 | 06 | Yes | 4 | Returning a dictionary, making the test tell our error from pyarrow's, and keeping the evidence, not just a total |
| 2026-12-31 | 07 | Yes | 2 | Handling `nan` |
