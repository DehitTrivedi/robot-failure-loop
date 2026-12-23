# 09. Summarize a signal

## Why it matters
Before you pick limits, you need to know what normal looks like.

## See it
| Value | min so far | max so far | sum so far |
|---|---|---|---|
| 4 | 4 | 4 | 4 |
| 1 | 1 | 4 | 5 |
| 7 | ? | ? | ? |

## Build
`summarize(values)` returns the min, max and mean. Go through the list once. Do not use `min`, `max`, `sum` or NumPy today.

## Examples
```python
summarize([4, 1, 7])  # {'min': 1, 'max': 7, 'mean': 4.0}
```

## Think about
- What should your first min and max be? Why not 0?
- What should an empty list do?
- Why does going through once matter for a huge file?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line

## Interview twin (optional, another day)
LeetCode 121, Best Time to Buy and Sell Stock
