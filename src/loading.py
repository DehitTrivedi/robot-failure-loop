import pyarrow.parquet as pq 

def load_columns(path, names):
    """
    1. Read the parquet file's schema first (this also raises FileNotFoundError if the file doesn't exist).
    2. If names is empty, return an empty dictionary.
    3. Check if any requested column in names is missing from the schema; if so, raise a ValueError: "Column(s) not found: <missing>. Available columns: <available>"
    4. Call pyarrow.parquet.read_table(path, columns=names) to load only the requested columns into a PyArrow Table.
    5. Build and return a dictionary mapping each column name to a plain Python list (using table[name].to_pylist()).
    """
    schema = pq.read_schema(path)
    available = schema.names

    missing = [name for name in names if name not in available]
    if missing:
        raise ValueError(
            f"Column(s) not found: {missing}. Available columns: {available}"
        )

    table = pq.read_table(path, columns=names)

    return {name: table[name].to_pylist() for name in names}