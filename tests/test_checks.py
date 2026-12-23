from src.checks import find_time_gaps
from src.checks import count_missing_frames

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
    