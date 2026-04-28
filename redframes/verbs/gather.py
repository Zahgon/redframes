from __future__ import annotations

import warnings

import pandas as pd  # pyright: ignore[reportMissingImports]

from ..checks import _check_type
from ..types import Column, Columns, LazyColumns, PandasDataFrame, PandasGroupedFrame


def _melt(
    df: PandasDataFrame,
    cols_to_keep: list[str],
    cols_to_gather: list[str],
    into: tuple[str, str],
) -> PandasDataFrame:
    pass


def _grouped_melt(df: PandasGroupedFrame, into: tuple[str, str]) -> PandasDataFrame:
    pass


def gather(
    df: PandasDataFrame | PandasGroupedFrame,
    columns: Columns | None = None,
    beside: LazyColumns | None = None,
    into: tuple[Column, Column] = ("variable", "value"),
) -> PandasDataFrame:
    pass
