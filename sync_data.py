import pandas as pd

<<<<<<< HEAD
def get_sync_data(dfs: dict, freq: str = '1min') -> pd.DataFrame:
=======
def get_sync_data(dfs: dict, freq: str = '1s') -> pd.DataFrame:
>>>>>>> b6db5233171de55b07fe7c81d664e43d4bae2a79
    """
    Synchronize multiple time-indexed DataFrames to a common timeline.

    Parameters:
    -----------
    dfs : dict
        Dictionary of the form {'label': df}, where:
        - label is a string to suffix the columns (e.g., 'polar', 'gps', etc.)
        - df is a pandas DataFrame with a DatetimeIndex

    freq : str
        Frequency string for the synchronization timeline (default '1s')

    Returns:
    --------
    pd.DataFrame
        A single synchronized DataFrame with all input DataFrames
        aligned on a common timeline and column names suffixed with their label.
    """
    if not dfs:
        raise ValueError("Input dictionary is empty.")
    
    # Validate input

    for label, df in dfs.items():
        if not isinstance(df, pd.DataFrame):
            raise TypeError(f"Value for '{label}' is not a DataFrame.")
        if not isinstance(df.index, pd.DatetimeIndex):
            raise TypeError(f"Index for '{label}' must be a DatetimeIndex.")

    # Determine overlapping time range
    start = max(df.index.min() for df in dfs.values())
    end = min(df.index.max() for df in dfs.values())
    
    if start >= end:
        raise ValueError("No overlapping time range across all dataframes.")

    # Create common timeline
    common_timeline = pd.date_range(start=start, end=end, freq=freq)

    # Reindex and suffix each DataFrame
    reindexed_dfs = []
    for label, df in dfs.items():
        aligned_df = df.reindex(common_timeline)
<<<<<<< HEAD
        # aligned_df = aligned_df.add_suffix(f'_{label}')
=======
        aligned_df = aligned_df.add_suffix(f'_{label}')
>>>>>>> b6db5233171de55b07fe7c81d664e43d4bae2a79
        reindexed_dfs.append(aligned_df)

    # Concatenate along columns
    df_synced = pd.concat(reindexed_dfs, axis=1)
<<<<<<< HEAD
    df_synced.index.name = "timestamp"
=======
>>>>>>> b6db5233171de55b07fe7c81d664e43d4bae2a79

    return df_synced