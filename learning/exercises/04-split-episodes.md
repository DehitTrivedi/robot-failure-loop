# 04. Split episodes

## Why it matters
All episodes sit in one long table. Every check needs one episode at a time.

## See it
```text
episode_index   0  0  0 | 1  1 | 2
row             0  1  2 | 3  4 | 5
                0: 0-2    1: 3-4  2: 5-5
```

## Build
`split_episodes(episode_index)` returns a dictionary from episode number to its first and last row.

## Examples
```python
split_episodes([0, 0, 0, 1, 1, 2])  # {0: (0, 2), 1: (3, 4), 2: (5, 5)}
split_episodes([])                  # {}
```

## Think about
- How do you know when a new episode starts?
- How is this like finding frozen runs?
- What if episode 0 appears again later in the list? Should that be an error?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line

## Interview twin (optional, another day)
LeetCode 228, Summary Ranges
