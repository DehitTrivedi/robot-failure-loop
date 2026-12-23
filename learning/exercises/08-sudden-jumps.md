# 08. Find sudden jumps

## Why it matters
A robot arm cannot teleport. If the position jumps, the data is wrong or something hit it.

## See it
```text
(0,0) ----5----> (3,4) -1-> (3,5)
        too far          fine
```

## Build
`find_jumps(points, max_distance)` returns the index of each point that is too far from the one before.

## Examples
```python
find_jumps([[0, 0], [3, 4], [3, 5]], 4)  # [1]
find_jumps([[0, 0]], 4)                  # []
```

## Think about
- How do you get the straight line distance between two points?
- How is this like `find_time_gaps`? Which parts are the same?
- How would you choose `max_distance` from real data?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line
