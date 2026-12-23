# 01. Find time gaps

## Why it matters
A model trained on data with hidden gaps learns the wrong timing.

## See it
| Index | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Timestamp | 0.0 | 0.1 | 0.5 | 0.6 |
| Since the one before | none | 0.1 | **0.4** | 0.1 |

## Build
`find_time_gaps(timestamps, fps)` in `src/checks.py`. It returns the index of the first frame after each gap. It handles one episode at a time.

## Examples
```python
find_time_gaps([0.0, 0.1, 0.5, 0.6], fps=10)  # [2]
find_time_gaps([0.0, 0.11, 0.2], fps=10)      # []
find_time_gaps([], fps=10)                    # []
```

## Think about
- How late must a frame be before one is really missing?
- Why is `!=` a bad idea with decimals?
- What should happen when `fps` is 0?

## Done when
- [ ] Written from a blank function, without looking
- [ ] All tests pass
- [ ] You can say why you chose your limit

## Agent note
The tests already exist. The owner has seen a finished version, so this is a rewrite from memory.
