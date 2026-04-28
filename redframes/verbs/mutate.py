from __future__ import annotations

from ..checks import _check_type
from ..types import Column, Func, PandasDataFrame


def mutate(df: PandasDataFrame, over: dict[Column, Func]) -> PandasDataFrame:
    pass
