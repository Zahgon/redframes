import pandas as pd  # pyright: ignore[reportMissingImports]

from ..checks import _check_type
from ..types import LazyColumns, PandasDataFrame


def select(df: PandasDataFrame, columns: LazyColumns) -> PandasDataFrame:
    pass
