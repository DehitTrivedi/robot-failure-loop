# 02. Count missing frames

## Why it matters
One lost frame is a hiccup. Thirty lost frames means the episode may be useless.

## See it
```text
expected   0.0  0.1  0.2  0.3  0.4  0.5
received   0.0  0.1   x    x    x   0.5   -> 3 missing
```

## Build
`count_missing_frames(timestamps, fps)` returns the total number of missing frames.

## Examples
```python
count_missing_frames([0.0, 0.1, 0.5, 0.6], fps=10)  # 3
count_missing_frames([0.1, 0.3], fps=10)            # 1
count_missing_frames([0.0, 0.1, 0.2], fps=10)       # 0
```

## Think about
- How many steps fit between 0.1 and 0.5? How many frames are missing from that?
- Run `(0.3 - 0.1) / 0.1` in Python. What does `int()` do to it? What does `round()` do?
- Should a slightly late frame count as missing?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line

## Interview twin (optional, another day)
LeetCode 268, Missing Number
