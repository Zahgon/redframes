from __future__ import annotations

import warnings

from ..checks import _check_type
from ..types import Column, Columns, PandasDataFrame


def combine(
    df: PandasDataFrame, columns: Columns, into: Column, sep: str, drop: bool = True
) -> PandasDataFrame:
    pass
