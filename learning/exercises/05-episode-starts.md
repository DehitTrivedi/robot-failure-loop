# 05. Check episode starts

## Why it matters
If the first frames of an episode are lost, the clock does not start at 0. You spotted this one yourself.

## See it
| Episode | First timestamp | Good? |
|---|---|---|
| 0 | 0.0 | yes |
| 1 | 0.3 | no, the start is missing |

## Build
`find_bad_starts(timestamps, episode_index)` returns the episodes that do not start at 0. Use your own `split_episodes`.

## Examples
```python
find_bad_starts([0.0, 0.1, 0.3, 0.4], [0, 0, 1, 1])  # [1]
find_bad_starts([0.0, 0.1, 0.0, 0.1], [0, 0, 1, 1])  # []
```

## Think about
- What if the two lists have different lengths?
- Is it safe to compare with exactly 0?
- Which part did you reuse instead of writing again?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line

## Interview twin (optional, another day)
LeetCode 1, Two Sum
