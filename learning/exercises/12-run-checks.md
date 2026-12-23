# 12. Run every check

## Why it matters
Adding a new check should take one line, not changes in five places.

## See it
```text
episode -> [ gaps | frozen | range | jumps ] -> one list of issues
```

## Build
`run_checks(episode, checks)` in `src/runner.py`. `checks` is a list of functions. Each takes an episode and returns a list of `Issue`. Wrap your existing checks to fit.

## Think about
- In Python a function can go in a list. How do you call it from there?
- If one check crashes, should the others still run?
- How would the reader find out that a check crashed?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line
- [ ] A check that crashes is reported, not hidden
