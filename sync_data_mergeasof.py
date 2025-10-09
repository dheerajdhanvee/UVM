import pandas as pd

def get_sync_data_merge_asof(dfs: dict, direction: str = 'nearest', tol: str = None) -> pd.DataFrame:
    """
    Synchronize multiple time-indexed DataFrames using merge_asof with optional tolerance.

    Parameters:
    -----------
    dfs : dict
        Dictionary of the form {'label': df}, where:
        - label is a string to suffix the columns (e.g., 'polar', 'gps', etc.)
        - df is a pandas DataFrame with a DatetimeIndex

    direction : str
        Direction for merge_asof: 'backward', 'forward', or 'nearest' (default 'nearest')

    tol : str
        Tolerance for timestamp matching (e.g., '1s', '500ms', '1min'). Rows outside this
        difference will result in NaN. Default None (no tolerance).

    Returns:
    --------
    pd.DataFrame
        A single synchronized DataFrame with all input DataFrames aligned using nearest
        timestamps and column names suffixed with their label.
    """
    if not dfs:
        raise ValueError("Input dictionary is empty.")

    # Convert tolerance to Timedelta
    tolerance = pd.Timedelta(tol) if tol else None

    # Ensure all DataFrames have DatetimeIndex
    for label, df in dfs.items():
        if not isinstance(df, pd.DataFrame):
            raise TypeError(f"Value for '{label}' is not a DataFrame.")
        if not isinstance(df.index, pd.DatetimeIndex):
            raise TypeError(f"Index for '{label}' must be a DatetimeIndex.")

    # Sort each DataFrame by index (required for merge_asof)
    dfs_sorted = {label: df.sort_index() for label, df in dfs.items()}

    # Start with the first DataFrame
    labels = list(dfs_sorted.keys())
    base_label = labels[0]
    base_df = dfs_sorted[base_label].copy()
    base_df = base_df.add_suffix(f'_{base_label}')

    # Iteratively merge the remaining DataFrames
    for label in labels[1:]:
        df_to_merge = dfs_sorted[label].copy().add_suffix(f'_{label}')
        base_df = pd.merge_asof(
            base_df.sort_index(),
            df_to_merge.sort_index(),
            left_index=True,
            right_index=True,
            direction=direction,
            tolerance=tolerance
        )

    return base_df