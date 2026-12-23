# 13. Build a quality report

## Why it matters
Nobody reads 500 issues. They read a summary.

## See it
```text
issues -> group by check -> count -> report.json

time_gap   12
frozen      3
```

## Build
`build_report(issues, total_episodes)` returns a dictionary: issues per check, the number of episodes with a problem, and the worst five episodes. Save it as JSON.

## Think about
- Count by hand with a plain dictionary first. Then look up `Counter`.
- An episode with three issues is still one bad episode. How do you count it once?
- What should the report say when there are no issues?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line

## Interview twin (optional, another day)
LeetCode 49, Group Anagrams
