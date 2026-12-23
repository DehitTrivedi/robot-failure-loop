# 14. Make a command line tool

## Why it matters
Now anyone can use your work with one command.

## See it
```text
$ python -m src.cli data/pusht --report report.json
206 episodes checked, ... with issues
```

## Build
`src/cli.py` using `argparse`. It loads the data, runs the checks, saves the report and prints a short summary.

## Think about
- What should the exit code be when problems are found? When the path is wrong?
- Which parts belong in the command line file, and which do not?
- Can a stranger run it from the README?

## Done when
- [ ] It works from a fresh terminal
- [ ] A wrong path gives one clear line, not a long error
- [ ] `--help` makes sense
