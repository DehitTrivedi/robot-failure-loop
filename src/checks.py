def find_time_gaps(timestamps, fps, tolerance=0.5):
    """Return indices i where the step from frame i to i+1 is longer than
    expected, i.e. frames were probably dropped.

    tolerance: fraction of a frame period allowed as jitter (0.5 → flag
    anything longer than 1.5 frame periods).
    """
    if fps <= 0:
        raise ValueError("fps must be positive")
    threshold = (1 / fps) * (1 + tolerance)
    return [i + 1 for i, (a, b) in enumerate(zip(timestamps, timestamps[1:])) if b - a > threshold]