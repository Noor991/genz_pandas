"""
genz_pandas - GenZ slang wrappers for pandas operations
"""

import pandas as pd
from typing import Union


def yeet(df: pd.DataFrame, *args, **kwargs) -> pd.DataFrame:
    """
    Remove rows that don't pass the vibe check.

    Wrapper around pandas.DataFrame.query() or boolean indexing.

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to filter
    *args
        Query string(s) or boolean Series/arrays. Multiple conditions are combined with &
    **kwargs
        Column = value pairs for filtering

    Returns
    -------
    pd.DataFrame
        Filtered dataframe

    Examples
    --------
    >>> df = pd.DataFrame({'mpg': [20, 30, 15], 'hp': [100, 150, 80]})
    >>> yeet(df, 'mpg > 20')
    >>> yeet(df, df['mpg'] > 20)
    >>> yeet(df, df['mpg'] > 20, df['hp'] > 90)
    """
    if args:
        # If first arg is a string, use query
        if isinstance(args[0], str):
            # Combine multiple query strings with &
            if len(args) > 1:
                conditions = " & ".join(
                    [str(arg) for arg in args if isinstance(arg, str)]
                )
                return df.query(conditions, **kwargs)
            return df.query(args[0], **kwargs)
        # Handle boolean Series/arrays
        elif isinstance(args[0], pd.Series):
            # Combine multiple boolean conditions with &
            mask = args[0]
            for arg in args[1:]:
                if isinstance(arg, pd.Series):
                    mask = mask & arg
            return df[mask]
        else:
            # Try to use it as a boolean mask
            mask = args[0]
            for arg in args[1:]:
                mask = mask & arg
            return df[mask]
    # If kwargs provided, use query with conditions
    if kwargs:
        conditions = " & ".join([f"{k} == {repr(v)}" for k, v in kwargs.items()])
        return df.query(conditions)
    return df


def vibe_check(df: pd.DataFrame, *columns) -> pd.DataFrame:
    """
    Keep only columns that matter.

    Wrapper around pandas.DataFrame[columns] or pandas.DataFrame.loc[:, columns]

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to select columns from
    *columns
        Column names to keep

    Returns
    -------
    pd.DataFrame
        Dataframe with selected columns

    Examples
    --------
    >>> df = pd.DataFrame({'mpg': [20, 30], 'hp': [100, 150], 'wt': [2.5, 3.0]})
    >>> vibe_check(df, 'mpg', 'hp')
    """
    if not columns:
        return df
    return df[list(columns)]


def glow_up(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """
    Transform your data into its best self.

    Wrapper around pandas.DataFrame.assign()

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to transform
    **kwargs
        Column assignments (name = expression)

    Returns
    -------
    pd.DataFrame
        Dataframe with new/modified columns

    Examples
    --------
    >>> df = pd.DataFrame({'mpg': [20, 30], 'hp': [100, 150]})
    >>> glow_up(df, kpg=df['mpg'] * 1.6)
    """
    return df.assign(**kwargs)


def no_cap(df, **kwargs):
    """
    Get real summary stats, no lies.

    Wrapper around pandas aggregation functions.
    If df is grouped, performs groupby().agg().
    Otherwise, returns a Series with summary statistics.

    Parameters
    ----------
    df : pd.DataFrame or pd.core.groupby.DataFrameGroupBy
        The dataframe or grouped dataframe to summarize
    **kwargs
        Aggregation functions. Can be:
        - name = ('column', 'function') for grouped data with named output
        - name = 'function' for simple aggregations
        - name = callable for custom functions

    Returns
    -------
    pd.DataFrame or pd.Series
        Summary statistics

    Examples
    --------
    >>> df = pd.DataFrame({'cyl': [4, 4, 6], 'mpg': [20, 25, 18], 'hp': [100, 150, 200]})
    >>> grouped = squad_up(df, 'cyl')
    >>> no_cap(grouped, avg_mpg=('mpg', 'mean'), max_hp=('hp', 'max'))
    """
    if isinstance(df, pd.core.groupby.DataFrameGroupBy):
        # For grouped data, use agg with named aggregations
        if kwargs:
            # Check if using tuple format for named aggregations
            named_agg = {}
            simple_agg = {}

            for key, value in kwargs.items():
                if isinstance(value, tuple) and len(value) == 2:
                    # Format: name = ('column', 'function')
                    col, func = value
                    named_agg[key] = pd.NamedAgg(column=col, aggfunc=func)
                else:
                    # Simple format: name = 'function' or callable
                    simple_agg[key] = value

            if named_agg:
                result = df.agg(**named_agg)
                if simple_agg:
                    # Combine both types
                    simple_result = df.agg(simple_agg)
                    return pd.concat([result, simple_result], axis=1)
                return result
            else:
                return df.agg(simple_agg)
        else:
            return df.describe()
    else:
        # For ungrouped data, return summary stats
        if kwargs:
            result = {}
            for key, value in kwargs.items():
                if callable(value):
                    result[key] = value(df)
                elif isinstance(value, tuple) and len(value) == 2:
                    col, func = value
                    if isinstance(func, str):
                        result[key] = getattr(df[col], func)()
                    else:
                        result[key] = func(df[col])
                elif isinstance(value, str) and value in df.columns:
                    result[key] = df[value].mean()  # Default to mean
                else:
                    result[key] = value
            return pd.Series(result)
        return df.describe()


def slay(
    df: pd.DataFrame, by, ascending: Union[bool, list] = True, **kwargs
) -> pd.DataFrame:
    """
    Sort by slay factor.

    Wrapper around pandas.DataFrame.sort_values()

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to sort
    by : str or list
        Column name(s) to sort by
    ascending : bool or list, default True
        Sort order
    **kwargs
        Additional arguments passed to sort_values()

    Returns
    -------
    pd.DataFrame
        Sorted dataframe

    Examples
    --------
    >>> df = pd.DataFrame({'mpg': [20, 30, 15], 'hp': [100, 150, 80]})
    >>> slay(df, 'mpg', ascending=False)
    """
    return df.sort_values(by=by, ascending=ascending, **kwargs)


def squad_up(df: pd.DataFrame, *by) -> pd.core.groupby.DataFrameGroupBy:
    """
    Group data into squads.

    Wrapper around pandas.DataFrame.groupby()

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to group
    *by : str or list
        Column name(s) to group by

    Returns
    -------
    pd.core.groupby.DataFrameGroupBy
        Grouped dataframe object

    Examples
    --------
    >>> df = pd.DataFrame({'cyl': [4, 4, 6], 'mpg': [20, 25, 18]})
    >>> grouped = squad_up(df, 'cyl')
    """
    if not by:
        return df.groupby([])
    if len(by) == 1:
        return df.groupby(by[0])
    return df.groupby(list(by))


def disband(df) -> pd.DataFrame:
    """
    Break up the squad.

    Wrapper around pandas reset_index() or ungrouping.

    Parameters
    ----------
    df : pd.core.groupby.DataFrameGroupBy or pd.DataFrame
        The grouped dataframe to ungroup, or a DataFrame to reset index

    Returns
    -------
    pd.DataFrame
        Ungrouped dataframe

    Examples
    --------
    >>> df = pd.DataFrame({'cyl': [4, 4, 6], 'mpg': [20, 25, 18]})
    >>> grouped = squad_up(df, 'cyl')
    >>> disband(grouped)
    """
    # If it's already a DataFrame, reset index if needed
    if isinstance(df, pd.DataFrame):
        return df.reset_index(drop=True)
    # For grouped data, get the original dataframe back
    if isinstance(df, pd.core.groupby.DataFrameGroupBy):
        if hasattr(df, "obj"):
            return df.obj
        # If it's been aggregated, it should already be a DataFrame
        # This shouldn't happen, but handle it anyway
        return df
    return df


def lowkey(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """
    Change names on the down-low.

    Wrapper around pandas.DataFrame.rename()

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to rename columns in
    **kwargs
        Column renaming (new_name = old_name)

    Returns
    -------
    pd.DataFrame
        Dataframe with renamed columns

    Examples
    --------
    >>> df = pd.DataFrame({'mpg': [20, 30], 'hp': [100, 150]})
    >>> lowkey(df, miles_per_gallon='mpg', horse_power='hp')
    """
    return df.rename(columns=kwargs)


def periodt(
    df: pd.DataFrame, subset=None, keep: str = "first", **kwargs
) -> pd.DataFrame:
    """
    Remove duplicates, and that's on periodt.

    Wrapper around pandas.DataFrame.drop_duplicates()

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to remove duplicates from
    subset : str or list, optional
        Column name(s) to consider for duplicates
    keep : {'first', 'last', False}, default 'first'
        Which duplicates to keep
    **kwargs
        Additional arguments passed to drop_duplicates()

    Returns
    -------
    pd.DataFrame
        Dataframe with duplicates removed

    Examples
    --------
    >>> df = pd.DataFrame({'cyl': [4, 4, 6], 'mpg': [20, 25, 18]})
    >>> periodt(df, subset='cyl')
    """
    return df.drop_duplicates(subset=subset, keep=keep, **kwargs)


def main_character(df: pd.DataFrame, column: str) -> pd.Series:
    """
    Extract a column (give it main character energy).

    Wrapper around pandas.DataFrame[column] or pandas.Series extraction.

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to extract from
    column : str
        Column name to extract

    Returns
    -------
    pd.Series
        The extracted column as a Series

    Examples
    --------
    >>> df = pd.DataFrame({'mpg': [20, 30, 15], 'hp': [100, 150, 80]})
    >>> mpg_values = main_character(df, 'mpg')
    """
    return df[column]


def send_it(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    """
    Take the top rows and send it.

    Wrapper around pandas.DataFrame.head()

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to take rows from
    n : int, default 5
        Number of rows to take

    Returns
    -------
    pd.DataFrame
        First n rows of the dataframe

    Examples
    --------
    >>> df = pd.DataFrame({'mpg': [20, 30, 15, 25, 22, 18]})
    >>> send_it(df, 3)
    """
    return df.head(n)


def its_giving(
    df: pd.DataFrame, *columns, normalize: bool = False, sort: bool = True, **kwargs
) -> pd.Series:
    """
    Count occurrences (it's giving statistics).

    Wrapper around pandas.DataFrame.value_counts() or pandas.DataFrame.groupby().size()

    Parameters
    ----------
    df : pd.DataFrame
        The dataframe to count
    *columns
        Column name(s) to count by
    normalize : bool, default False
        Return proportions rather than counts
    sort : bool, default True
        Sort by counts
    **kwargs
        Additional arguments passed to value_counts()

    Returns
    -------
    pd.Series
        Counts of unique values

    Examples
    --------
    >>> df = pd.DataFrame({'cyl': [4, 4, 6, 6, 8], 'gear': [3, 4, 3, 4, 3]})
    >>> its_giving(df, 'cyl')
    >>> its_giving(df, 'cyl', 'gear')
    """
    if not columns:
        # If no columns specified, count all rows (return length)
        return pd.Series({"count": len(df)})
    if len(columns) == 1:
        return df[columns[0]].value_counts(normalize=normalize, sort=sort, **kwargs)
    else:
        # Multiple columns - use groupby().size()
        grouped = df.groupby(list(columns)).size()
        if normalize:
            grouped = grouped / grouped.sum()
        if sort:
            grouped = grouped.sort_values(ascending=False)
        return grouped
