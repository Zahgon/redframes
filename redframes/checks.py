from __future__ import annotations

from .types import (
    Any,
    Columns,
    LazyColumns,
    PandasDataFrame,
    PandasIndex,
    PandasRangeIndex,
)


def _check_type(argument: Any, against: type | set[type | None]) -> None:
    pass


def _check_values(values: Any, type: type) -> None:
    pass


def _check_keys(columns: LazyColumns | None, against: Columns | PandasIndex) -> None:
    pass


def _check_index(df: PandasDataFrame) -> None:
    pass


def _check_columns(df: PandasDataFrame) -> None:
    pass


def _check_file(path: str) -> None:
    pass
