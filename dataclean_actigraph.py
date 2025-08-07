import pandas as pd

def process_actigraph_files(filepath):
   
    #  Convert to strings in case they aren't
    df= pd.read_csv(filepath, header=1)

    df= df[['date', 'epoch', 'axis1', 'axis2', 'axis3', 'vm']]
    df['date'] = df['date'].astype(str)
    df['epoch'] = df['epoch'].astype(str)

    # Combine and convert to datetime
    df['timestamp'] = pd.to_datetime(df['date'] + ' ' + df['epoch'], format='%m/%d/%Y %I:%M:%S %p')
    df= df.drop(columns= ['date', 'epoch'])
    df= df[['timestamp', 'axis1', 'axis2', 'axis3', 'vm']]
    df= df.set_index('timestamp').sort_index()

    return df