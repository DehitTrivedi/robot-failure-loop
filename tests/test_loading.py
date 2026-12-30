import pyarrow as pa 
import pyarrow.parquet as pq
import pytest 

from src.loading import load_columns

@pytest.fixture
def tiny_parquet(tmp_path):
    file_path = tmp_path / "tiny.parquet"
    table = pa.table({
        "timestamp" : [0.0, 0.1, 0.0],
        "episode_index" : [0, 0, 1],
        "reward" : [0.5, 0.7, 0.2],
    })
    pq.write_table(table, file_path)
    return file_path

def test_single_column(tiny_parquet):
    result = load_columns(tiny_parquet, ["timestamp"])
    assert result == {"timestamp" : [0.0, 0.1, 0.0]}

def test_multiple_columns(tiny_parquet):
    result = load_columns(tiny_parquet, ["timestamp", "episode_index"])
    assert result == {
        "timestamp" : [0.0, 0.1, 0.0],
        "episode_index" : [0, 0, 1],
    }

def test_empty_names_returns_empty_dict(tiny_parquet):
    result = load_columns(tiny_parquet, [])
    assert result == {}

def test_missing_column_raises_helpful_error(tiny_parquet):
    with pytest.raises(ValueError) as exc_info:
        load_columns(tiny_parquet, ["timestamp", "speed"])

    assert type(exc_info.value) is ValueError
    assert str(exc_info.value) == (
        "Column(s) not found: ['speed']. "
        "Available columns: ['timestamp', 'episode_index', 'reward']"
    )

def test_missing_file_raises_file_not_found(tmp_path):
    missing_path = tmp_path / "nope.parquet"
    with pytest.raises(FileNotFoundError):
        load_columns(missing_path, [])
