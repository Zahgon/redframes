import uuid

import pandas as pd  # pyright: ignore[reportMissingImports]

from ..checks import _check_type
from ..types import Column, PandasDataFrame


def spread(df: PandasDataFrame, column: Column, using: Column) -> PandasDataFrame:
    pass
