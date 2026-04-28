from ..checks import _check_type
from ..types import Column, NewValue, OldValue, PandasDataFrame


def replace(
    df: PandasDataFrame, over: dict[Column, dict[OldValue, NewValue]]
) -> PandasDataFrame:
    pass
