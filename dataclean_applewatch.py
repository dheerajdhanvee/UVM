import pandas as pd
from datetime import datetime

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
    
    return df_hr, df_stepcount