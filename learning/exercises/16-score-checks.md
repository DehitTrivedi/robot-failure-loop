# 16. Score your checks

## Why it matters
"It works" is an opinion. Precision and recall are evidence. Agents are scored the same way in stage 2.

## See it
```text
you broke:    2  3  4
check found:  1  2  3

right: 2, 3   false alarm: 1   missed: 4
```

## Build
`score(found, expected)` returns precision and recall. Then break 50 episodes with your fault functions and score each check.

## Examples
```python
score({1, 2, 3}, {2, 3, 4})  # precision 2/3, recall 2/3
```

## Think about
- Say it in words: of the ones I flagged, how many were real? Of the real ones, how many did I find?
- What if nothing was found? Avoid dividing by zero.
- For robot data, which is worse: a false alarm or a miss?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line
- [ ] You have a small table with real scores for each check

## Interview twin (optional, another day)
LeetCode 349, Intersection of Two Arrays
