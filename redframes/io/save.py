from ..checks import _check_file, _check_type
from ..core import DataFrame


def save(df: DataFrame, path: str, **kwargs) -> None:
    """Save a rf.DataFrame to a csv file (opposite of `load`)

    Example:

    ```python
    rf.save(df, "example.csv")
    ```
    """
    pass
