# 22. Record to MCAP

## Why it matters
MCAP is a common log format for robots. Opening your own recording in a robotics tool feels great.

## See it
```text
time ->
/state    . . . . . .
/action   . . . . . .
/issues       !
```

## Build
Write one episode to an MCAP file with separate topics for state, action and issues. Open it in Foxglove.

## Examples
Install `mcap` and read its Python examples first.

## Think about
- Why keep signals in separate topics?
- MCAP times are in nanoseconds. How do you convert yours?
- What can you see in Foxglove that your plot did not show?

## Done when
- [ ] The file opens in Foxglove
- [ ] A test reads it back and gets the same number of messages
- [ ] You saved a screenshot for the README
