import pandas as pd

def process_activepal_files(filepath):
    #  Convert to strings in case they aren't
    df= pd.read_csv(filepath)
    df['Time'] = pd.to_datetime(df['Time'], format='%m/%d/%y %I:%M %p')
    df.rename(columns= {'Time': 'timestamp'}, inplace= True)
    df=  df.drop(columns= "Time(approx)")
    df= df.set_index('timestamp').sort_index()

    return df