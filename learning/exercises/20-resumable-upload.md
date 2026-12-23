# 20. Upload that can resume

## Why it matters
Pull the cable halfway. When it comes back, it should carry on, not start again.

## See it
```text
a done   b done   c FAIL   d waiting
run again: skip a, skip b, upload c, upload d
```

## Build
`upload_pending(manifest, store, state_path)` in `src/upload.py`. Write down what is finished after each file. Use a simple fake store first, such as a local folder.

## Think about
- When exactly do you save the state: before or after the upload? What goes wrong each way?
- What if the program stops while writing the state file?
- What if a file changed since it was uploaded?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line
- [ ] A test makes the store fail halfway, runs again, and nothing is lost or sent twice

## Agent note
This may take two days. Splitting it is fine.

## Interview twin (optional, another day)
LeetCode 933, Number of Recent Calls
