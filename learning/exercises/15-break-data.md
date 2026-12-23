# 15. Break the data on purpose

## Why it matters
How do you know your checks work? Break good data and see if they notice.

## See it
```text
good  0.0 0.1 0.2 0.3 0.4
drop  0.0 0.1  x   x  0.4   <- you know the answer, because you did it
```

## Build
In `src/faults.py`: `drop_frames(rows, start, count)` and `freeze_signal(values, start, count)`. Both return a new list and leave the original alone.

## Examples
```python
drop_frames([10, 11, 12, 13, 14], 2, 2)  # [10, 11, 14]
freeze_signal([1, 2, 3, 4], 1, 3)        # [1, 2, 2, 2]
```

## Think about
- How can a test prove that the original did not change?
- What if `start + count` goes past the end?
- What is the difference between copying a list and naming it twice?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line
