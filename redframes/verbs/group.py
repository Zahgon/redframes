from __future__ import annotations

from ..checks import _check_type
from ..types import LazyColumns, PandasDataFrame, PandasGroupedFrame


def group(df: PandasDataFrame, by: LazyColumns) -> PandasGroupedFrame:
    pass
