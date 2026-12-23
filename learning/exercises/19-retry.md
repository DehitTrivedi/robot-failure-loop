# 19. Retry when it fails

## Why it matters
Robots lose their connection all the time. One failure should not lose the data.

## See it
```text
try 1 fail -> wait 1s -> try 2 fail -> wait 2s -> try 3 ok
```

## Build
`retry(action, attempts, delay, sleep)` calls `action()`. On an error it waits, doubles the wait and tries again. After the last attempt it raises the error.

## Examples
`sleep` is passed in, so tests can use a fake one and finish at once.

## Think about
- Should it wait after the last failure?
- Which errors should not be retried? Think of a wrong password.
- How do you test the waits without waiting?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line
- [ ] Tests take less than one second
