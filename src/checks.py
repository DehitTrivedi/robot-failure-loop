def find_time_gaps(timestamps, fps, tolerance=0.5):
    """
    Function to return the index for which there is a gap in the timestamp.
    The function returns the list index after the corrupted/lost frame. 

    The tolerance is the fraction of a frame period allowed as jitter.
    """
    if fps <= 0:
        raise ValueError("fps must be positive")
    threshold = (1 / fps) * (1 + tolerance)
    return [i + 1 for i, (a, b) in enumerate(zip(timestamps, timestamps[1:])) if b - a > threshold]