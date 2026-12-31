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

def count_missing_frames(timestamps, fps):
    """
    Function to return the number of frames lost. 
    1. First check the FPS is not zero 
    2. Frames lost is one less than the steps, Frames lost = step - 1
    3. For each consecutive timestamps take a difference, multiply the difference by fps and then round the difference to get the steps 
    4. Return the total frames lost at end 
    """
    #1. First check the FPS is not zero
    if fps <= 0:
        raise ValueError("fps must be positive")
    
    total_lost = 0
    for a, b in zip(timestamps, timestamps[1:]):
        steps=round((b - a)*fps)       #For each consecutive timestamps take a difference, multiply the difference by fps and then round the difference to get the steps 
        total_lost += max(0, steps -1) #Frames lost is one less than the steps, Frames lost = step - 1
    return total_lost                  #Return the total frames lost at end 

def find_frozen_runs(values, min_length):
    """
    1. Start at index 0 and loop through values comparing each item with the next.
    2. When the value changes, check if the run length is >= min_length.
    3. If it is, append (start, i) to results, then reset start = i + 1 for the next run.
    4. After the loop, check the final run (len(values) - start >= min_length) and append (start, len(values) - 1) if it qualifies.
    5. Returns a list of inclusive (start, end) tuples: [(s1, e1), (s2, e2), ..., (sn, en)].
    6. If values is empty, returns [].
    """
    results = []
    start = 0

    for i in range(len(values) - 1):
        if values[i] != values[i + 1]:
            if (i - start + 1) >= min_length:
                results.append((start, i))
            start = i + 1

    if values and (len(values) - start) >= min_length:
        results.append((start, len(values) - 1))

    return results

def split_episodes(episode_index):
    """
    1. Start with an empty dictionary `results = {}` and `start = 0`.
    2. Loop through `episode_index` comparing each row (`i`) with the next (`i + 1`).
    3. When the episode changes (`episode_index[i] != episode_index[i + 1]`):
       - If the episode number is already in `results`, raise a ValueError (no non-contiguous duplicates).
       - Otherwise, save `results[episode] = (start, i)` and reset `start = i + 1`.
    4. After the loop, if `episode_index` is not empty, handle the last episode the same way
       (check for duplicate key, then save `results[last_episode] = (start, len(episode_index) - 1)`).
    5. Return `results` — a dictionary mapping `{episode: (start, end)}`, or `{}` if the input is empty.
    """
    if not episode_index:
        return {}
    results = {}
    start = 0

    for i in range(len(episode_index) - 1):
        if episode_index[i] != episode_index[i+1]:
            episode = episode_index[i]
            if episode in results:
                raise ValueError(f"Duplicate non-contiguous episode: {episode}")
            results[episode] = (start,i)
            start = i + 1

    last_episode = episode_index[-1]
    if last_episode in results:
        raise ValueError(f"Duplicate non-contiguous episode: {last_episode}")
    results[last_episode] = (start, len(episode_index) - 1)

    return results

def find_bad_starts(timestamps, episode_index, fps):
    """
    Function to find the bad starts to the episode - Returns list of episode index with a bad start 

    1. validate that fps > 0 and both list have same length
    2. Use split_episodes to get the episode_index and the start index. 
    3. For each episode check if the abs(timestamps[start]) > 1/(2*fps) 
    4. If it is outside of the threshold, append the episode index to bad_starts
    5. Return bad_starts list []
    """
    if fps <= 0:
        raise ValueError("fps must be positive")
    if len(timestamps) != len(episode_index):
        raise ValueError("timestamps and the episode_index must be of same length")

    threshold = 1/(2*fps)
    episodes = split_episodes(episode_index)
    bad_starts = []

    for episode, (start, _end) in episodes.items():
        if abs(timestamps[start]) > threshold:
            bad_starts.append(episode)

    return bad_starts

def find_out_of_range(points, low, high):
    """
    Function to return the indices of points that are out of bound
    1. Start with an empty list and make sure the size of all point is same
    2. If the points is empty return empty list
    3. then check all the values for each point, if there are lower or higher than our limit 
    4. if the point is out of bound, add that index to the list 
    5. return the list of indexs for which the points were out of bound
    """
    out_of_range = []
    if not points:
        return out_of_range

    expected_size = len(points[0])
    for i, point in enumerate(points):
        if len(point) != expected_size:
            raise ValueError("All points must have the same size")
        if any(not (low <= val <= high) for val in point):
            out_of_range.append(i)

    return out_of_range
