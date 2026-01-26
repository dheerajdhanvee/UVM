import pandas as pd
from datetime import datetime
<<<<<<< HEAD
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
=======

def process_apple_files(filepath):
    """
    Reads a Polar CSV file and returns a processed DataFrame with proper datatypes
    and a timestamp column starting from start_time incremented by 1 second.
    """
    # Extract meta info from header rows
    df = pd.read_csv(filepath, header=None, low_memory=False)
    df= df.rename(columns={0: "Data"})
    df['feature']= df['Data'].apply(lambda x: x.split(";")[-2])
    df['value']=  df['Data'].apply(lambda x: x.split(";")[-1])
    df['time']=  df['Data'].apply(lambda x: x.split(";")[-3])
    df['Date']=  df['Data'].apply(lambda x: x.split(";")[-4])


    df['feature']= df['feature'].apply(lambda x: x.replace(" ", ""))
    df['value']= df['value'].apply(lambda x: x.replace(" ", ""))
    df['time']= df['time'].apply(lambda x: x.replace(" ", ""))
    df['Date']= df['Date'].apply(lambda x: x.replace(" ", ""))

    df['time'] = df['time'].apply(lambda x: datetime.strptime(x, "%H:%M:%S").time())
    df['Date'] = pd.to_datetime(df['Date'], format='%m-%d-%Y')

    # df['full_timestamp'] = df.apply(lambda row: datetime.combine(row['Date'].date(), row['timestamp'].time()), axis=1)
    df['timestamp'] = df.apply(
    lambda row: datetime.combine(row['Date'], row['time']),
    axis=1
)
    
    df.drop(columns='Data', inplace= True)
    df= df[['timestamp', 'feature', 'value']]

    df_hr= df[df['feature']=='heartRate'].reset_index(drop= True)
    df_hr= df_hr.drop(columns= 'feature')
    df_hr= df_hr.rename(columns= {'value': 'Apple_HR'})
    df_hr['Apple_HR']= df_hr['Apple_HR'].astype(float)

    df_hr = df_hr[~df_hr.index.duplicated(keep='first')]
    df_hr =df_hr.set_index('timestamp').sort_index()
    
    df_stepcount= df[df['feature']=='stepCount'].reset_index(drop= True)
    df_stepcount= df_stepcount.drop(columns= 'feature')
    df_stepcount= df_stepcount.rename(columns= {'value': 'Apple_stepcount'})
    df_stepcount['Apple_stepcount']= df_stepcount['Apple_stepcount'].astype(float)

    df_stepcount = df_stepcount[~df_stepcount.index.duplicated(keep='first')]
    df_stepcount = df_stepcount.set_index('timestamp').sort_index()
>>>>>>> b6db5233171de55b07fe7c81d664e43d4bae2a79
    
    return df_hr, df_stepcount