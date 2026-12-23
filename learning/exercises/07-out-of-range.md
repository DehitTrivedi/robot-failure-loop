# 07. Find out of range values

## Why it matters
A position outside the workspace means a bad reading or a crash.

## See it
```text
          high
   +-----------+
   |  .  .     |   .  <- outside
   |     .     |
   +-----------+
 low
```

## Build
`find_out_of_range(points, low, high)` returns the index of every point where any number is below `low` or above `high`.

## Examples
```python
find_out_of_range([[1, 2], [5, 99], [3, 3]], 0, 10)  # [1]
find_out_of_range([[0, 10]], 0, 10)                  # []
```

## Think about
- Are the limits themselves allowed?
- How will you pick limits for PushT? Look at the data first.
- What if a value is `nan`? Try `float('nan') > 10`.

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line
