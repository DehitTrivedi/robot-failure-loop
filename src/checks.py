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