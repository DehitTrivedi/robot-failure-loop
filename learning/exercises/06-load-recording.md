# 06. Load a real recording

## Why it matters
So far you used tiny lists. Now your checks meet real data.

## See it
```text
parquet file -> table -> columns -> plain Python lists -> your checks
```

## Build
`load_columns(path, names)` in `src/loading.py` returns a dictionary from column name to a list. Then write a short script that splits PushT into episodes and runs your checks on each one.

## Examples
Use `pyarrow.parquet.read_table`. You may read its documentation.

## Think about
- What should happen if the file does not exist? If a column is missing?
- How many problems did you find in PushT? Do you believe the number?
- How would you check your own result by hand for one episode?

## Done when
- [ ] Your checks run on every episode
- [ ] You wrote the real numbers in `NOTES.md`
- [ ] A missing column gives a clear error

## Agent note
Tests can use a tiny parquet file made in pytest's `tmp_path`.
