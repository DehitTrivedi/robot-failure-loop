# Roadmap

One exercise a day, at your own pace. Each one adds a real piece to the project.

```text
STAGE 1  recordings -> read -> check quality -> report -> version -> upload
STAGE 2  bad moments -> agent -> likely cause + evidence -> score the agent
STAGE 3  good data -> train policy -> compress -> Jetson -> measure -> repeat
```

## Stage 1: Data engine

| # | Exercise | Skill |
|---|---|---|
| 01 | Find time gaps | Loops, indexes, decimals |
| 02 | Count missing frames | Rounding |
| 03 | Find frozen runs | Remembering state in a loop |
| 04 | Split episodes | Dictionaries, grouping |
| 05 | Check episode starts | Reusing your own functions |
| 06 | Load a real recording | Files, data shapes, errors |
| 07 | Find out of range values | 2D data, conditions |
| 08 | Find sudden jumps | Distance, geometry |
| 09 | Summarize a signal | One pass over data |
| 10 | See an episode | Plotting |
| 11 | Describe an issue | Dataclasses |
| 12 | Run every check | Functions as values |
| 13 | Build a quality report | Counting, JSON |
| 14 | Make a command line tool | argparse, exit codes |
| 15 | Break the data on purpose | Copying, not changing input |
| 16 | Score your checks | Sets, precision, recall |
| 17 | Fingerprint a file | Hashing, reading in chunks |
| 18 | Compare two versions | Dictionary comparison |
| 19 | Retry when it fails | Errors, backoff |
| 20 | Upload that can resume | State, recovery |
| 21 | Upload to S3 | AWS, Terraform |
| 22 | Record to MCAP | Robot log format, Foxglove |
| 23 | Test on every push | CI |
| 24 | Finish and demo | README, timed rebuild |

**Stage 1 is done when** one command checks the dataset, writes a report and
uploads a versioned copy that survives a failed connection.

## Stage 2: Failure agent (outline)

Write these exercises when stage 1 is finished, using what was learned.

- Define what a failure is, and label a small set by hand
- Turn one episode into evidence an LLM can read
- A single LLM call that suggests a cause and cites frames
- Check that every cited frame exists and supports the claim
- Tools the agent can call: get frames, get signal, run a check
- Score against the hand labels, and list where it is wrong
- Tracing and cost per episode

## Stage 3: Model on Jetson (outline)

- Train a tiny policy from scratch: state in, action out
- Add images, then compare with the first one
- Fine tune a small open VLA model
- Measure success rate before and after adding selected data
- Compress to INT8 and compare speed and accuracy
- Run on the Jetson and measure delay and power
