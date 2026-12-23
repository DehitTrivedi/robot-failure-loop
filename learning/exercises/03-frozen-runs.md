# 03. Find frozen runs

## Why it matters
A stuck sensor keeps sending the same value. Timestamps look perfect, so nothing else notices.

## See it
```text
index   0  1  2  3  4
value   1  5  5  5  2
           ^-----^     frozen from 1 to 3
```

## Build
`find_frozen_runs(values, min_length)` returns `(start, end)` for every stretch where the value does not change for at least `min_length` frames. Both ends are included.

## Examples
```python
find_frozen_runs([1, 5, 5, 5, 2], 3)  # [(1, 3)]
find_frozen_runs([5, 5, 5], 3)        # [(0, 2)]
find_frozen_runs([1, 1, 2, 2, 2], 2)  # [(0, 1), (2, 4)]
find_frozen_runs([1, 2, 3], 2)        # []
```

## Think about
- What do you need to remember as you move along the list?
- What happens if the frozen part is at the very end?
- A robot can also stand still on purpose. How would you tell the difference?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line

## Interview twin (optional, another day)
LeetCode 485, Max Consecutive Ones
