# 17. Fingerprint a file

## Why it matters
If one byte changes, you must know. Otherwise you cannot repeat an experiment.

## See it
```text
file -> read 1 MB -> read 1 MB -> ... -> 9f2c...e1
same file, same fingerprint, always
```

## Build
`file_sha256(path)` in `src/versions.py`. Read the file in chunks. Then `build_manifest(folder)`, which returns a dictionary from relative path to fingerprint.

## Think about
- Why not read the whole file at once?
- Why save the relative path and not the full one?
- Does the order of files matter if you compare two manifests?

## Done when
- [ ] You wrote the tests before the code
- [ ] All tests pass
- [ ] You can explain every line
- [ ] Your result matches `shasum -a 256 <file>`
