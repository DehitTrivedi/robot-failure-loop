# 18. Compare two versions

## Why it matters
"The model got worse" is easy to solve when you can see exactly which data changed.

## See it
| File | Old | New | Result |
|---|---|---|---|
| a | 1 | 1 | same |
| b | 1 | 2 | changed |
| c | 1 | none | removed |
| d | none | 1 | added |

## Build
`diff_manifests(old, new)` returns the added, removed and changed files, sorted.

## Examples
```python
diff_manifests({'a': '1', 'b': '1', 'c': '1'}, {'a': '1', 'b': '2', 'd': '1'})
# {'added': ['d'], 'removed': ['c'], 'changed': ['b']}
```

## Think about
- Can you do it with sets?
- Can you do it without sets? Which is easier to read?
- Why sort the result?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line

## Interview twin (optional, another day)
LeetCode 242, Valid Anagram
