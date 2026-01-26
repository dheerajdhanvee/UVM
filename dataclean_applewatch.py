import pandas as pd
from datetime import datetime
import os


def process_apple_files(filepath):

    """
    Reads Apple/Polar data files (CSV, XLS, XLSX) and returns processed DataFrames
    for heart rate and step count with proper timestamps.
    """
    # Determine file extension
    ext = os.path.splitext(filepath)[1].lower()
    
    # Read file depending on extension
    if ext == '.csv':
        df = pd.read_csv(filepath, header=None, low_memory=False)
    elif ext in ['.xls', '.xlsx']:
        df = pd.read_excel(filepath, header=None)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    
    # Standardize column
    df = df.rename(columns={0: "Data"})
    
    # Split data into components
    df['feature'] = df['Data'].apply(lambda x: str(x).split(";")[-2].replace(" ", ""))
    df['value'] = df['Data'].apply(lambda x: str(x).split(";")[-1].replace(" ", ""))
    df['time'] = df['Data'].apply(lambda x: str(x).split(";")[-3].replace(" ", ""))
    df['Date'] = df['Data'].apply(lambda x: str(x).split(";")[-4].replace(" ", ""))
    
    # Convert to proper datatypes
    df['time'] = df['time'].apply(lambda x: datetime.strptime(x, "%H:%M:%S").time())
    df['Date'] = pd.to_datetime(df['Date'], format='%m-%d-%Y', errors='coerce')
    
    # Combine date and time into timestamp
    df['timestamp'] = df.apply(lambda row: datetime.combine(row['Date'], row['time']), axis=1)
    
    # Drop raw Data column and reorder
    df.drop(columns='Data', inplace=True)
    df = df[['timestamp', 'feature', 'value']]
    
    # Process heart rate
    df_hr = df[df['feature'] == 'heartRate'].copy()
    df_hr.drop(columns='feature', inplace=True)
    df_hr.rename(columns={'value': 'apple_hr'}, inplace=True)
    df_hr['apple_hr'] = pd.to_numeric(df_hr['apple_hr'], errors='coerce')
    df_hr = df_hr[~df_hr.index.duplicated(keep='first')].set_index('timestamp').sort_index()
    
    # Process step count
    df_stepcount = df[df['feature'] == 'stepCount'].copy()
    df_stepcount.drop(columns='feature', inplace=True)
    df_stepcount.rename(columns={'value': 'apple_step_count'}, inplace=True)
    df_stepcount['apple_step_count'] = pd.to_numeric(df_stepcount['apple_step_count'], errors='coerce')
    df_stepcount = df_stepcount[~df_stepcount.index.duplicated(keep='first')].set_index('timestamp').sort_index()
    
    return df_hr, df_stepcount