import uuid

from ..checks import _check_type
from ..types import Column, Columns, PandasDataFrame


def split(
    df: PandasDataFrame, column: Column, into: Columns, sep: str, drop: bool = True
) -> PandasDataFrame:
    pass
