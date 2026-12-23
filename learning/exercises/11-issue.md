# 11. Describe an issue

## Why it matters
Your checks return different things: numbers, pairs, lists. A report needs one shape.

## See it
| check | episode | start | end | message |
|---|---|---|---|---|
| time_gap | 4 | 57 | 57 | 3 frames missing |

## Build
A dataclass `Issue` in `src/issues.py` with the fields above. It should not be possible to change one after it is made.

## Think about
- Why is this better than a dictionary?
- What should happen if `end` is smaller than `start`?
- What does `frozen=True` do? Try changing a field.

## Done when
- [ ] Bad values raise a clear error
- [ ] Two equal issues compare as equal
- [ ] You can explain what a dataclass writes for you
