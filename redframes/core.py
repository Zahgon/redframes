from __future__ import annotations

import pprint
import warnings

from .checks import _check_type
from .types import (
    Any,
    Column,
    Columns,
    DateTime,
    Direction,
    Func,
    Join,
    LazyColumns,
    NewColumn,
    NewValue,
    NumpyArray,
    NumpyType,
    OldColumn,
    OldValue,
    PandasDataFrame,
    PandasGroupedFrame,
    Value,
    Values,
)
from .verbs import (
    accumulate,
    append,
    combine,
    cross,
    dedupe,
    denix,
    drop,
    fill,
    filter,
    gather,
    group,
    join,
    mutate,
    pack,
    rank,
    rename,
    replace,
    rollup,
    sample,
    select,
    shuffle,
    sort,
    split,
    spread,
    take,
    unpack,
)


def _wrap(data: PandasDataFrame) -> DataFrame:
    """Unsafe version of redframes.io.wrap()"""
    pass


class _TakeMixin:
    def __init__(self, data: PandasDataFrame | PandasGroupedFrame) -> None:
        self._data = data

    def take(self, rows: int, **kwargs) -> DataFrame:
        """Take any number of rows (from the top/bottom)

        Examples:

        ```python
        df = rf.DataFrame({"foo": range(10)})
        ```
        |   foo |
        |------:|
        |     0 |
        |     1 |
        |     2 |
        |     3 |
        |     4 |
        |     5 |
        |     6 |
        |     7 |
        |     8 |
        |     9 |

        From "head":

        ```python
        df.take(1)
        ```
        |   foo |
        |------:|
        |     0 |

        From "tail":

        ```python
        df.take(-2)
        ```
        |   foo |
        |------:|
        |     8 |
        |     9 |
        """
        pass


class _InterchangeMixin(_TakeMixin):
    def __init__(self, data: PandasDataFrame) -> None:
        self._data = data

    def __array__(self) -> NumpyArray:
        pass

    def __dataframe__(self, nan_as_null=False, allow_copy=True) -> "PandasDataFrameXchg":  # type: ignore
        pass

    def __len__(self) -> int:
        pass

    @property
    def iloc(self):
        pass


class _CommonMixin(_TakeMixin):
    def __init__(self, data: PandasDataFrame | PandasGroupedFrame) -> None:
        self._data = data

    def accumulate(self, column: Column, into: Column) -> DataFrame:
        """Run a cumulative sum over a column

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2, 3, 4]})
        ```
        |   foo |
        |------:|
        |     1 |
        |     2 |
        |     3 |
        |     4 |

        ```python
        df.accumulate("foo", into="cumsum")
        ```
        |   foo |   cumsum |
        |------:|---------:|
        |     1 |        1 |
        |     2 |        3 |
        |     3 |        6 |
        |     4 |       10 |
        """
        pass

    def gather(
        self,
        columns: Columns | None = None,
        beside: LazyColumns | None = None,
        into: tuple[Column, Column] = ("variable", "value"),
    ):
        """Gather columns into rows (opposite of spread)

        Examples:

        ```python
        df = rf.DataFrame({
            "foo": [1, 2, 1, 2],
            "bar": ["A", "B", "C", "D"],
            "baz": ["!", "@", "#", "$"],
            "jaz": range(4)
        })
        ```
        |   foo | bar   | baz   |   jaz |
        |------:|:------|:------|------:|
        |     1 | A     | !     |     0 |
        |     2 | B     | @     |     1 |
        |     1 | C     | #     |     2 |
        |     2 | D     | $     |     3 |

        All columns:

        ```python
        df.gather()
        ```
        | variable   | value   |
        |:-----------|:--------|
        | foo        | 1       |
        | foo        | 2       |
        | foo        | 1       |
        | foo        | 2       |
        | bar        | A       |
        | bar        | B       |
        | bar        | C       |
        | bar        | D       |
        | baz        | !       |
        | baz        | @       |
        | baz        | #       |
        | baz        | $       |
        | jaz        | 0       |
        | jaz        | 1       |
        | jaz        | 2       |
        | jaz        | 3       |

        Multiple columns:

        ```python
        df.gather(["foo", "bar"], into=("var", "val"))
        ```
        | baz   |   jaz | var   | val   |
        |:------|------:|:------|:------|
        | !     |     0 | foo   | 1     |
        | @     |     1 | foo   | 2     |
        | #     |     2 | foo   | 1     |
        | $     |     3 | foo   | 2     |
        | !     |     0 | bar   | A     |
        | @     |     1 | bar   | B     |
        | #     |     2 | bar   | C     |
        | $     |     3 | bar   | D     |

        All columns beside:

        ```python
        df.group(["foo", "bar"]).gather(into=("variable", "value"))
        ```
        |   foo | bar   | variable   | value   |
        |------:|:------|:-----------|:--------|
        |     1 | A     | baz        | !       |
        |     2 | B     | baz        | @       |
        |     1 | C     | baz        | #       |
        |     2 | D     | baz        | $       |
        |     1 | A     | jaz        | 0       |
        |     2 | B     | jaz        | 1       |
        |     1 | C     | jaz        | 2       |
        |     2 | D     | jaz        | 3       |
        """
        pass

    def pack(self, column: Column, sep: str) -> DataFrame:
        """Collate and concatenate row values for a target column (opposite of unpack)

        Examples:

        ```python
        df = rf.DataFrame({
            "foo": ["A", "A", "B", "A", "B", "C"],
            "bar": [1, 2, 3, 4, 5, 6]
        })
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     1 |
        | A     |     2 |
        | B     |     3 |
        | A     |     4 |
        | B     |     5 |
        | C     |     6 |

        Pack all rows:

        ```python
        df.pack("foo", sep="+")
        ```
        | foo         |
        |:------------|
        | A+A+B+A+B+C |

        Pack rows by Group:

        ```python
        df.group("foo").pack("bar", sep="|")
        ```
        | foo   | bar   |
        |:------|:------|
        | A     | 1|2|4 |
        | B     | 3|5   |
        | C     | 6     |
        """
        pass

    def rank(
        self,
        column: Column,
        into: Column,
        descending: bool = False,
    ) -> DataFrame:
        """Rank order values in a column

        Example:

        ```python
        df = rf.DataFrame({"foo": [2, 3, 3, 99, 1000, 1, -6, 4]})
        ```
        |   foo |
        |------:|
        |     2 |
        |     3 |
        |     3 |
        |    99 |
        |  1000 |
        |     1 |
        |    -6 |
        |     4 |

        ```python
        df.rank("foo", into="rank", descending=True)
        ```
        |   foo |   rank |
        |------:|-------:|
        |     2 |      5 |
        |     3 |      4 |
        |     3 |      4 |
        |    99 |      2 |
        |  1000 |      1 |
        |     1 |      6 |
        |    -6 |      7 |
        |     4 |      3 |
        """
        pass

    def rollup(self, over: dict[Column, tuple[Column, Func]]) -> DataFrame:
        """Apply summary functions and/or statistics to target columns

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2, 3, 4, 5], "bar": [99, 100, 1, -5, 2]})
        ```
        |   foo |   bar |
        |------:|------:|
        |     1 |    99 |
        |     2 |   100 |
        |     3 |     1 |
        |     4 |    -5 |
        |     5 |     2 |

        ```python
        df.rollup({
            "fcount": ("foo", rf.stat.count),
            "fmean": ("foo", rf.stat.mean),
            "fsum": ("foo", rf.stat.sum),
            "fmax": ("foo", rf.stat.max),
            "bmedian": ("bar", rf.stat.median),
            "bmin": ("bar", rf.stat.min),
            "bstd": ("bar", rf.stat.std)
        })
        ```
        |   fcount |   fmean |   fsum |   fmax |   bmedian |   bmin |   bstd |
        |---------:|--------:|-------:|-------:|----------:|-------:|-------:|
        |        5 |       3 |     15 |      5 |         2 |     -5 |  54.93 |
        """
        pass

    def summarize(self, over: dict[Column, tuple[Column, Func]]) -> DataFrame:
        pass


class GroupedFrame(_CommonMixin):
    """GroupedFrame compatible with: `accumulate`, `gather`, `pack`, `rank`, `rollup`, `take`"""

    def __repr__(self) -> str:
        pass

    def _repr_html_(self) -> str:
        pass


class DataFrame(_CommonMixin, _InterchangeMixin):
    def __init__(self, data: dict[Column, Values] | None = None) -> None:
        """Initialize a DataFrame with a standard dictionary

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": ["A", "B"]})
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A     |
        |     2 | B     |
        """
        pass

    def __eq__(self, rhs: Any) -> bool:
        """Check if two DataFrames are equal to each other

        Example:

        ```python
        adf = rf.DataFrame({"foo": [1]})
        bdf = rf.DataFrame({"bar": [1]})
        cdf = rf.DataFrame({"foo": [1]})
        print(adf == bdf)
        print(adf == cdf)
        # False
        # True
        ```
        """
        pass

    def __getitem__(self, key: Column) -> Values:
        """Retrive values (as a python list) from a specified column

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": ["A", "B"]})
        df["foo"]
        # [1, 2]
        ```
        """
        pass

    def __repr__(self) -> str:
        pass

    def _repr_html_(self) -> str:
        pass

    def __str__(self) -> str:
        """Return string constructor (for copy-and-pasting)

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": ["A", "B"]})
        str(df)
        # "rf.DataFrame({'foo': [1, 2], 'bar': ['A', 'B']})"
        ```
        """
        pass

    @property
    def columns(self) -> Columns:
        """Inspect column keys (names)

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": ["A", "B"], "baz": [True, False]})
        df.columns
        # ['foo', 'bar', 'baz']
        ```
        """
        pass

    @property
    def dimensions(self) -> dict[str, int]:
        """Inspect DataFrame shape

        Example:

        ```python
        df = rf.DataFrame({"foo": range(10), "bar": range(10, 20)})
        df.dimensions
        # {'rows': 10, 'columns': 2}
        ```
        """
        pass

    @property
    def empty(self) -> bool:
        """Inspect if DataFrame is "empty"

        Example:

        ```python
        df = rf.DataFrame()
        df.empty
        # True
        ```
        """
        pass

    @property
    def memory(self) -> str:
        """Interrogate DataFrame (deep) memory usage

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2, 3], "bar": ["A", "B", "C"]})
        df.memory
        # '326B'
        ```
        """
        pass

    @property
    def types(self) -> dict[Column, type]:
        """Inspect column types

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": ["A", "B"], "baz": [True, False]})
        df.types
        # {'foo': int, 'bar': object, 'baz': bool}
        ```
        """
        pass

    def append(self, other: DataFrame) -> DataFrame:
        """Append rows from another DataFrame

        Example:

        ```python
        df1 = rf.DataFrame({"foo": [1, 2], "bar": ["A", "B"]})
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A     |
        |     2 | B     |

        ```python
        df2 = rf.DataFrame({"bar": ["C", "D"], "foo": [3, 4], "baz": ["$", "@"]})
        ```
        | bar   |   foo | baz   |
        |:------|------:|:------|
        | C     |     3 | $     |
        | D     |     4 | @     |

        ```python
        df1.append(df2)
        ```
        |   foo | bar   | baz   |
        |------:|:------|:------|
        |     1 | A     | nan   |
        |     2 | B     | nan   |
        |     3 | C     | $     |
        |     4 | D     | @     |
        """
        pass

    def combine(
        self, columns: Columns, into: Column, sep: str, drop: bool = True
    ) -> DataFrame:
        """Combine multiple columns into a single column (opposite of `split`)

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": ["A", "B"]})
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A     |
        |     2 | B     |

        ```python
        df.combine(["bar", "foo"], into="baz", sep="::", drop=True)
        ```
        | baz   |
        |:------|
        | A::1  |
        | B::2  |
        """
        pass

    def cross(
        self, rhs: DataFrame | None = None, postfix: tuple[str, str] = ("_lhs", "_rhs")
    ) -> DataFrame:
        """Cross join columns from another DataFrame

        Examples:

        ```python
        df = rf.DataFrame({"foo": ["a", "b", "c"], "bar": [1, 2, 3]})
        ```
        | foo   |   bar |
        |:------|------:|
        | a     |     1 |
        | b     |     2 |
        | c     |     3 |

        Self:

        ```python
        df.cross()
        ```

        | foo_lhs   |   bar_lhs | foo_rhs   |   bar_rhs |
        |:----------|----------:|:----------|----------:|
        | a         |         1 | a         |         1 |
        | a         |         1 | b         |         2 |
        | a         |         1 | c         |         3 |
        | b         |         2 | a         |         1 |
        | b         |         2 | b         |         2 |
        | b         |         2 | c         |         3 |
        | c         |         3 | a         |         1 |
        | c         |         3 | b         |         2 |
        | c         |         3 | c         |         3 |

        Two DataFrames:

        ```python
        dfa = rf.DataFrame({"foo": [1, 2, 3]})
        dfb = rf.DataFrame({"bar": [1, 2, 3]})
        dfa.cross(dfb, postfix=("_a", "_b"))
        ```

        |   foo |   bar |
        |------:|------:|
        |     1 |     1 |
        |     1 |     2 |
        |     1 |     3 |
        |     2 |     1 |
        |     2 |     2 |
        |     2 |     3 |
        |     3 |     1 |
        |     3 |     2 |
        |     3 |     3 |
        """
        pass

    def dedupe(self, columns: LazyColumns | None = None) -> DataFrame:
        """Remove duplicate rows

        Examples:

        ```python
        df = rf.DataFrame({"foo": [1, 1, 2, 2], "bar": ["A", "A", "B", "A"]})
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A     |
        |     1 | A     |
        |     2 | B     |
        |     2 | A     |

        All columns:

        ```python
        df.dedupe()
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A     |
        |     2 | B     |
        |     2 | A     |

        Single column:

        ```python
        df.dedupe("foo")
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A     |
        |     2 | B     |

        Multiple columns:

        ```python
        df.dedupe(["foo", "bar"])
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A     |
        |     2 | B     |
        |     2 | A     |
        """
        pass

    def denix(self, columns: LazyColumns | None = None) -> DataFrame:
        """Remove rows with *NaN/None* values

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, None, 3, None, 5, 6], "bar": [1, None, 3, 4, None, None]})
        ```
        |   foo |   bar |
        |------:|------:|
        |     1 |     1 |
        |   nan |   nan |
        |     3 |     3 |
        |   nan |     4 |
        |     5 |   nan |
        |     6 |   nan |

        All columns:

        ```python
        df.denix()
        ```
        |   foo |   bar |
        |------:|------:|
        |     1 |     1 |
        |     3 |     3 |

        Single column:

        ```python
        df.denix("bar")
        ```
        |   foo |   bar |
        |------:|------:|
        |     1 |     1 |
        |     3 |     3 |
        |   nan |     4 |

        Multiple columns:

        ```python
        df.denix(["foo", "bar"])
        ```
        |   foo |   bar |
        |------:|------:|
        |     1 |     1 |
        |     3 |     3 |
        """
        pass

    def drop(self, columns: LazyColumns) -> DataFrame:
        """Drop entire columns

        Examples:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": [3, 4], "baz": [5, 6]})
        ```
        |   foo |   bar |   baz |
        |------:|------:|------:|
        |     1 |     3 |     5 |
        |     2 |     4 |     6 |

        ```python
        df.drop("baz")
        ```
        |   foo |   bar |
        |------:|------:|
        |     1 |     3 |
        |     2 |     4 |

        ```python
        df.drop(["foo", "baz"])
        ```
        |   bar |
        |------:|
        |     3 |
        |     4 |
        """
        pass

    def fill(
        self,
        columns: LazyColumns | None = None,
        direction: Direction | None = None,
        constant: Value | None = None,
    ) -> DataFrame:
        """Fill missing values "down", "up", or with a constant

        Examples:

        ```python
        df = rf.DataFrame({"foo": [1, None, None, 2, None], "bar": [None, "A", None, "B", None]})
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 |       |
        |   nan | A     |
        |   nan |       |
        |     2 | B     |
        |   nan |       |

        Constant (all columns):

        ```python
        df.fill(constant=0)
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | 0     |
        |     0 | A     |
        |     0 | 0     |
        |     2 | B     |
        |     0 | 0     |

        Down (all columns):

        ```python
        df.fill(direction="down")
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 |       |
        |     1 | A     |
        |     1 | A     |
        |     2 | B     |
        |     2 | B     |

        Down (single column):

        ```python
        df.fill("foo", direction="down")
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 |       |
        |     1 | A     |
        |     1 |       |
        |     2 | B     |
        |     2 |       |

        Up (single/mutiple columns):

        ```python
        df.fill(["foo"], direction="up")
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 |       |
        |     2 | A     |
        |     2 |       |
        |     2 | B     |
        |   nan |       |
        """
        pass

    def filter(self, func: Func) -> DataFrame:
        """Keep rows matching specific conditions

        Compatible operators: `|`, `&`, `< <= == != >= >`, `isin`

        Examples:

        ```python
        df = rf.DataFrame({"foo": ["A", "A", "A", "B"], "bar": [1, 2, 3, 4]})
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     1 |
        | A     |     2 |
        | A     |     3 |
        | B     |     4 |

        Single condition:

        ```python
        df.filter(lambda row: row["foo"].isin(["A"]))
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     1 |
        | A     |     2 |
        | A     |     3 |

        And (multiple conditions):

        ```python
        df.filter(lambda row: (row["foo"] == "A") & (row["bar"] <= 2))
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     1 |
        | A     |     2 |

        Or (multiple conditions):

        ```python
        df.filter(lambda row: (row["foo"] == "B") | (row["bar"] == 1))
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     1 |
        | B     |     4 |
        """
        pass

    def group(self, by: LazyColumns) -> GroupedFrame:
        """Prepare groups for compatible verbs

        Compatible verbs: `accumulate`, `gather`, `pack`, `rank`, `rollup`, `take`

        Example:

        ```python
        df = rf.DataFrame({"foo": ["A", "A", "A", "B", "B"], "bar": [1, 2, 3, 4, 5], "baz": [9, 7, 7, 5, 6]})
        ```
        | foo   |   bar |   baz |
        |:------|------:|------:|
        | A     |     1 |     9 |
        | A     |     2 |     7 |
        | A     |     3 |     7 |
        | B     |     4 |     5 |
        | B     |     5 |     6 |

        + `accumulate`:

        ```python
        df.group("foo").accumulate("bar", into="bar_cumsum")
        ```
        | foo   |   bar |   baz |   bar_cumsum |
        |:------|------:|------:|-------------:|
        | A     |     1 |     9 |            1 |
        | A     |     2 |     7 |            3 |
        | A     |     3 |     7 |            6 |
        | B     |     4 |     5 |            4 |
        | B     |     5 |     6 |            9 |

        + `gather`:

        ```python
        df.group("foo").gather()
        ```
        | foo   | variable   |   value |
        |:------|:-----------|--------:|
        | A     | bar        |       1 |
        | A     | bar        |       2 |
        | A     | bar        |       3 |
        | B     | bar        |       4 |
        | B     | bar        |       5 |
        | A     | baz        |       9 |
        | A     | baz        |       7 |
        | A     | baz        |       7 |
        | B     | baz        |       5 |
        | B     | baz        |       6 |

        + `pack`:

        ```python
        df.group("foo").pack("bar", sep=":")
        ```
        | foo   | bar   |
        |:------|:------|
        | A     | 1:2:3 |
        | B     | 4:5   |


        + `rank`:

        ```python
        df.group("foo").rank("baz", into="baz_rank", descending=True)
        ```
        | foo   |   bar |   baz |   baz_rank |
        |:------|------:|------:|-----------:|
        | A     |     1 |     9 |          1 |
        | A     |     2 |     7 |          2 |
        | A     |     3 |     7 |          2 |
        | B     |     4 |     5 |          2 |
        | B     |     5 |     6 |          1 |

        + `rollup`:

        ```python
        df.group("foo").rollup({
            "bar_mean": ("bar", rf.stat.mean),
            "baz_min": ("baz", rf.stat.min)
        })
        ```
        | foo   |   bar_mean |   baz_min |
        |:------|-----------:|----------:|
        | A     |        2   |         7 |
        | B     |        4.5 |         5 |

        + `take`:

        ```python
        df.group("foo").take(1)
        ```
        | foo   |   bar |   baz |
        |:------|------:|------:|
        | A     |     1 |     9 |
        | B     |     4 |     5 |

        """
        pass

    def join(
        self,
        rhs: DataFrame,
        on: LazyColumns,
        how: Join = "left",
        postfix: tuple[str, str] = ("_lhs", "_rhs"),
    ) -> DataFrame:
        """Join columns from another DataFrame

        Examples:

        ```python
        adf = rf.DataFrame({"foo": ["A", "B", "C"], "bar": [1, 2, 3]})
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     1 |
        | B     |     2 |
        | C     |     3 |

        ```python
        bdf = rf.DataFrame({"foo": ["A", "B", "D"], "baz": ["!", "@", "#"]})
        ```
        | foo   | baz   |
        |:------|:------|
        | A     | !     |
        | B     | @     |
        | D     | #     |

        Left join:

        ```python
        adf.join(bdf, on="foo", how="left")
        ```
        | foo   |   bar | baz   |
        |:------|------:|:------|
        | A     |     1 | !     |
        | B     |     2 | @     |
        | C     |     3 | nan   |

        Right join:

        ```python
        adf.join(bdf, on="foo", how="right")
        ```
        | foo   |   bar | baz   |
        |:------|------:|:------|
        | A     |     1 | !     |
        | B     |     2 | @     |
        | D     |   nan | #     |

        Inner join:

        ```python
        adf.join(bdf, on="foo", how="inner")
        ```
        | foo   |   bar | baz   |
        |:------|------:|:------|
        | A     |     1 | !     |
        | B     |     2 | @     |

        Full join:

        ```python
        adf.join(bdf, on="foo", how="full")
        ```
        | foo   |   bar | baz   |
        |:------|------:|:------|
        | A     |     1 | !     |
        | B     |     2 | @     |
        | C     |     3 | nan   |
        | D     |   nan | #     |
        """
        pass

    def mutate(self, over: dict[Column, Func]) -> DataFrame:
        """Create a new, or overwrite an existing column

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2, 3]})
        ```
        |   foo |
        |------:|
        |     1 |
        |     2 |
        |     3 |

        ```python
        df.mutate({
            "bar": lambda row: float(row["foo"]),
            "baz": lambda row: "X" + str(row["bar"] * 2),
            "jaz": lambda _: "Jazz"
        })
        ```
        |   foo |   bar | baz   | jaz   |
        |------:|------:|:------|:------|
        |     1 |     1 | X2.0  | Jazz  |
        |     2 |     2 | X4.0  | Jazz  |
        |     3 |     3 | X6.0  | Jazz  |
        """
        pass

    def rename(self, columns: dict[OldColumn, NewColumn]) -> DataFrame:
        """Rename column keys (from "old" to "new")

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": [3, 4]})
        ```
        |   foo |   bar |
        |------:|------:|
        |     1 |     3 |
        |     2 |     4 |

        ```python
        df.rename({"foo": "oof", "bar": "rab"})
        ```
        |   oof |   rab |
        |------:|------:|
        |     1 |     3 |
        |     2 |     4 |

        """
        pass

    def replace(self, over: dict[Column, dict[OldValue, NewValue]]) -> DataFrame:
        """Replace matching values within columns (from "old" to "new")

        Example:

        ```python
        df = rf.DataFrame({"foo": [1, 2, 2, 2, 1], "bar": [1, "A", "B", True, False]})
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | 1     |
        |     2 | A     |
        |     2 | B     |
        |     2 | True  |
        |     1 | False |

        ```python
        df.replace({
            "foo": {2: 222},
            "bar": {False: 0, True: 1, "A": 2, "B": 3}
        })
        ```
        |   foo |   bar |
        |------:|------:|
        |     1 |     1 |
        |   222 |     2 |
        |   222 |     3 |
        |   222 |     1 |
        |     1 |     0 |
        """
        pass

    def sample(self, rows: int | float, seed: int | None = None) -> DataFrame:
        """Randomly sample any number of rows

        Examples:

        ```python
        df = rf.DataFrame({"foo": range(10), "bar": range(10, 20)})
        ```
        |   foo |   bar |
        |------:|------:|
        |     0 |    10 |
        |     1 |    11 |
        |     2 |    12 |
        |     3 |    13 |
        |     4 |    14 |
        |     5 |    15 |
        |     6 |    16 |
        |     7 |    17 |
        |     8 |    18 |
        |     9 |    19 |

        Single row:

        ```python
        df.sample(1)
        ```
        |   foo |   bar |
        |------:|------:|
        |     7 |    17 |

        Multiple rows:

        ```python
        df.sample(3)
        ```
        |   foo |   bar |
        |------:|------:|
        |     4 |    14 |
        |     1 |    11 |
        |     6 |    16 |

        Percentage of total rows (30%):

        ```python
        df.sample(0.3)
        ```
        |   foo |   bar |
        |------:|------:|
        |     4 |    14 |
        |     3 |    13 |
        |     1 |    11 |
        """
        pass

    def select(self, columns: LazyColumns) -> DataFrame:
        """Select specific columns

        Examples:

        ```python
        df = rf.DataFrame({"foo": [1, 2], "bar": [3, 4], "baz": [5, 6]})
        ```
        |   foo |   bar |   baz |
        |------:|------:|------:|
        |     1 |     3 |     5 |
        |     2 |     4 |     6 |

        Single column:

        ```python
        df.select("foo")
        ```
        |   foo |
        |------:|
        |     1 |
        |     2 |

        Multiple columns:

        ```python
        df.select(["foo", "baz"])
        ```
        |   foo |   baz |
        |------:|------:|
        |     1 |     5 |
        |     2 |     6 |
        """
        pass

    def shuffle(self, seed: int | None = None) -> DataFrame:
        """Shuffle the order of all rows

        Example:

        ```python
        df = rf.DataFrame({"foo": range(5), "bar": range(5, 10)})
        ```
        |   foo |   bar |
        |------:|------:|
        |     0 |     5 |
        |     1 |     6 |
        |     2 |     7 |
        |     3 |     8 |
        |     4 |     9 |

        ```python
        df.shuffle()
        ```
        |   foo |   bar |
        |------:|------:|
        |     4 |     9 |
        |     2 |     7 |
        |     3 |     8 |
        |     0 |     5 |
        |     1 |     6 |
        """
        pass

    def sort(self, columns: LazyColumns, descending: bool = False) -> DataFrame:
        """Sort rows by specific columns

        Examples:

        ```python
        df = rf.DataFrame({"foo": ["Z", "X", "A", "A"], "bar": [2, -2, 4, -4]})
        ```
        | foo   |   bar |
        |:------|------:|
        | Z     |     2 |
        | X     |    -2 |
        | A     |     4 |
        | A     |    -4 |

        Single column:

        ```python
        df.sort("bar")
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |    -4 |
        | X     |    -2 |
        | Z     |     2 |
        | A     |     4 |

        Descending order:

        ```python
        df.sort("bar", descending=True)
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     4 |
        | Z     |     2 |
        | X     |    -2 |
        | A     |    -4 |

        Multiple columns:

        ```python
        df.sort(["foo", "bar"], descending=False)
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |    -4 |
        | A     |     4 |
        | X     |    -2 |
        | Z     |     2 |
        """
        pass

    def split(
        self, column: Column, into: Columns, sep: str, drop: bool = True
    ) -> DataFrame:
        """Split a single column into multiple columns (opposite of `combine`)

        Example:

        ```python
        df = rf.DataFrame({"foo": ["A::1", "B::2", "C:3"]})
        ```
        | foo   |
        |:------|
        | A::1  |
        | B::2  |
        | C:3   |

        ```python
        df.split("foo", into=["foo", "bar"], sep="::", drop=True)
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     1 |
        | B     |     2 |
        | C:3   |       |
        """
        pass

    def spread(self, column: Column, using: Column) -> DataFrame:
        """Spread rows into columns (opposite of `gather`)

        Example:

        ```python
        df = rf.DataFrame({"foo": ["A", "A", "A", "B", "B", "B", "B"], "bar": [1, 2, 3, 4, 5, 6, 7]})
        ```
        | foo   |   bar |
        |:------|------:|
        | A     |     1 |
        | A     |     2 |
        | A     |     3 |
        | B     |     4 |
        | B     |     5 |
        | B     |     6 |
        | B     |     7 |

        ```python
        df.spread("foo", using="bar")
        ```
        |   A |   B |
        |----:|----:|
        |   1 |   4 |
        |   2 |   5 |
        |   3 |   6 |
        | nan |   7 |
        """
        pass

    def unpack(self, column: Column, sep: str) -> DataFrame:
        """'Explode' concatenated row values into multiple rows (opposite of `pack`)

        Example:

        ```python
        df = rf.DataFrame({
            "foo": [1, 2, 3, 4],
            "bar": ["A:B", "B:C:D", "D:E", "F"]
        })
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A:B   |
        |     2 | B:C:D |
        |     3 | D:E   |
        |     4 | F     |

        ```python
        df.unpack("bar", sep=":")
        ```
        |   foo | bar   |
        |------:|:------|
        |     1 | A     |
        |     1 | B     |
        |     2 | B     |
        |     2 | C     |
        |     2 | D     |
        |     3 | D     |
        |     3 | E     |
        |     4 | F     |
        """
        pass
