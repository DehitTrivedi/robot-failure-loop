"""Run basic data-quality checks on the PushT parquet recording.

Loads timestamp, episode_index, and observation.state from the PushT dataset
and runs four checks:
  - bad starts (whole file, at 10 fps)
  - time gaps (per episode, at 10 fps)
  - missing frames (per episode, at 10 fps)
  - frozen state runs (per episode, 10+ consecutive identical frames, >= 1.0 s)

Prints per-episode details (using file row numbers) whenever an issue is found,
followed by an aggregate summary.

Usage:
    .venv/bin/python -m scripts.check_pusht
"""

from src.checks import (
    count_missing_frames,
    find_bad_starts,
    find_frozen_runs,
    find_time_gaps,
    split_episodes,
)
from src.loading import load_columns

PATH = "data/pusht/data/chunk-000/file-000.parquet"
FPS = 10
MIN_FROZEN_LENGTH = 10


def main():
    data = load_columns(PATH, ["timestamp", "episode_index", "observation.state"])
    timestamps = data["timestamp"]
    episode_index = data["episode_index"]
    states = data["observation.state"]

    bad_starts = find_bad_starts(timestamps, episode_index, fps=FPS)
    episodes = split_episodes(episode_index)

    episodes_checked = 0
    total_time_gaps = 0
    total_missing_frames = 0
    total_frozen_runs = 0

    for ep_id, (start, end) in episodes.items():
        ep_timestamps = timestamps[start : end + 1]
        ep_states = states[start : end + 1]

        gaps = find_time_gaps(ep_timestamps, fps=FPS)
        missing = count_missing_frames(ep_timestamps, fps=FPS)
        frozen = find_frozen_runs(ep_states, min_length=MIN_FROZEN_LENGTH)

        if gaps or missing or frozen:
            gap_rows = [start + i for i in gaps]
            frozen_rows = [(start + s, start + e) for s, e in frozen]
            print(
                f"Episode {ep_id} (file rows {start}-{end}): "
                f"gaps at file rows {gap_rows}, "
                f"{missing} missing frames, "
                f"frozen runs at file rows {frozen_rows}"
            )

        total_time_gaps += len(gaps)
        total_missing_frames += missing
        total_frozen_runs += len(frozen)
        episodes_checked += 1

    print(f"File: {PATH}")
    print(f"Episodes checked: {episodes_checked}")
    if bad_starts:
        print(f"Bad starts: {len(bad_starts)} (episodes: {bad_starts})")
    else:
        print("Bad starts: 0")
    print(f"Total time gaps: {total_time_gaps}")
    print(f"Total missing frames: {total_missing_frames}")
    print(f"Total frozen runs (min_length={MIN_FROZEN_LENGTH}): {total_frozen_runs}")


if __name__ == "__main__":
    main()
