from src.checks import find_time_gaps
from src.checks import count_missing_frames
from src.checks import find_frozen_runs
from src.checks import split_episodes
from src.checks import find_bad_starts
from src.checks import find_out_of_range

import pytest

def test_steady_recording_has_no_gaps():
    assert find_time_gaps([0.0, 0.1, 0.2, 0.3], fps=10) == []


def test_reports_the_index_after_a_gap():
    assert find_time_gaps([0.0, 0.1, 0.5, 0.6], fps=10) == [2]


def test_small_jitter_is_not_a_gap():
    assert find_time_gaps([0.0, 0.11, 0.2], fps=10) == []


def test_empty_and_single_frame():
    assert find_time_gaps([], fps=10) == []
    assert find_time_gaps([0.0], fps=10) == []
    assert count_missing_frames([], fps=10) == 0
    assert count_missing_frames([0.0], fps=10) == 0

def test_zero_fps_raises_value_error():
    with pytest.raises(ValueError):
        find_time_gaps([0.0, 0.11, 0.2], fps=0)

def test_zero_fps_frames():
    with pytest.raises(ValueError):
        count_missing_frames([0.0, 0.1, 0.3, 0.43, 0.7], fps=0)

def test_missing_frames():
    assert count_missing_frames([0.0, 0.1, 0.3, 0.43, 0.7], fps=10) == 3
    assert count_missing_frames([0.1, 0.3], fps=10) == 1

def test_duplicate_frame():
    assert count_missing_frames([0.0, 0.1, 0.1, 0.3], fps=10) == 1

#Frozen run tests 
def test_frozen_frames():
    assert find_frozen_runs([2,3,4,4,4,5,6,7,7], min_length=2) == [(2,4),(7,8)]

def test_no_frozen_frame():
    assert find_frozen_runs([2,3,4,5,6,7], min_length=2) == []

def test_minLength_frames():
    assert find_frozen_runs([2,3,4,4,4,5,6,7,7], min_length=3) == [(2,4)]

def test_missing_frozen_frames():
    assert find_frozen_runs([], min_length=2) == []

#Episode Index test 
def test_split_episodes_normal():
    assert split_episodes([0,0,1,1,1,2]) == {0: (0,1), 1: (2,4), 2: (5,5)}

def test_split_episodes_empty():
    assert split_episodes([]) == {}

def test_split_episodes_single_row():
    assert split_episodes([5]) == {5: (0,0)}

def test_split_episodes_repeated_episode():
    with pytest.raises(ValueError, match="Duplicate non-contiguous episode: 0"):
        split_episodes([0,0,1,1,0])

def test_split_episodes_repeated_episode_in_middle():
    with pytest.raises(ValueError, match="Duplicate non-contiguous episode: 0"):
        split_episodes([0, 0, 1, 1, 0, 2])

#Test for Bad Starts 
def test_find_bad_starts_all_good():
    assert find_bad_starts([0.0, 0.1, 0.2, 0.0, 0.1, 0.05],[0, 0, 0, 1, 1, 2], fps=10) == []

def test_find_bad_starts_catches_first_and_later():
    assert find_bad_starts([0.5, 0.6, 0.0, 0.1, 1.2, 1.3],[0, 0, 1, 1, 2, 2], fps=10) == [0,2]

def test_find_bad_starts_empty():
    assert find_bad_starts([],[], fps=10) == []

def test_find_bad_starts_negative_timestamp():
    assert find_bad_starts([-0.5, 0.0, 0.0], [0, 0, 1], fps=10) == [0]

def test_find_bad_starts_mismatches_lengths():
    with pytest.raises(ValueError):
        find_bad_starts([0.0, 0.1], [0], fps=10)

def test_find_bad_starts_one_frame_lost():
    assert find_bad_starts([0.1, 0.2, 0.0, 0.1], [0, 0, 1, 1], fps=10) == [0]

def test_find_bad_starts_zero_fps_raises():
    with pytest.raises(ValueError):
        find_bad_starts([0.0, 0.1], [0, 0], fps = 0)

# Out of range tests
def test_find_out_of_range_mixed_and_multiple_bad_values():
    # D ([13, -5]) has two bad values but should only appear once
    points = [[1, 2], [4, 12], [7, 7], [13, -5]]
    assert find_out_of_range(points, low=0, high=10) == [1, 3]


def test_find_out_of_range_boundaries_are_inside():
    points = [[0, 10], [0, 0], [10, 10], [3, 10]]
    assert find_out_of_range(points, low=0, high=10) == []


def test_find_out_of_range_barely_outside():
    points = [[6, 10.1], [-0.01, 5]]
    assert find_out_of_range(points, low=0, high=10) == [0, 1]


def test_find_out_of_range_empty():
    assert find_out_of_range([], low=0, high=10) == []


def test_find_out_of_range_higher_dimensions():
    # Works for 6-joint robot arms, not just 2D [x, y]
    points = [
        [3, 5, 2, 8, 9, 1],
        [3, 5, 2, 8, 14, 1],
    ]
    assert find_out_of_range(points, low=0, high=10) == [1]


def test_find_out_of_range_negative_bounds():
    points = [[-5, -2], [-10, -1], [-11, -5], [-5, 0]]
    assert find_out_of_range(points, low=-10, high=-1) == [2, 3]

def test_find_out_of_range_mismatched_point_sizes_raises():
    with pytest.raises(ValueError):
        find_out_of_range([[1, 2], [3, 4, 5]], low=0, high=10)

def test_find_out_of_range_nan_is_flagged():
    points = [[1, 2], [float("nan"), 5], [7, 7]]
    assert find_out_of_range(points, low=0, high=10) == [1]
