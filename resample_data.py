import pandas as pd

def get_resampled_data(df, frequency= '1min'):
    # Assume df is your DataFrame
    # Make sure 'timestamp' is a datetime index
    df.index = pd.to_datetime(df.index)

    # Resample to 1-minute intervals
    # Numeric columns: take mean, categorical columns (like N/S, E/W): take first non-null
    numeric_cols = df.select_dtypes(include='number').columns
    categorical_cols = df.select_dtypes(exclude='number').columns

    df_resampled = pd.DataFrame()

    # Numeric: mean over 1-minute
    df_resampled[numeric_cols] = df[numeric_cols].resample(frequency).mean()

    # Categorical: take first value
    for col in categorical_cols:
        df_resampled[col] = df[col].resample(frequency).first()

    return df_resampled