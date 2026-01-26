import pandas as pd
<<<<<<< HEAD
import os

def process_actigraph_files(filepath):
    """
    Reads ActiGraph data files (CSV, XLS, XLSX) and returns a processed DataFrame
    with datetime index and axis columns.
    """
    # Determine file extension
    ext = os.path.splitext(filepath)[1].lower()
    
    # Read file depending on extension
    if ext == '.csv':
        df = pd.read_csv(filepath, header=1, low_memory=False)
    elif ext in ['.xls', '.xlsx']:
        df = pd.read_excel(filepath, header=1)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    
    # Keep relevant columns (adjust if some columns are missing)
    required_cols = ['date', 'epoch', 'axis1', 'axis2', 'axis3', 'vm']
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    
    df = df[required_cols]
    
    # Convert to strings in case they aren't
    df['date'] = df['date'].astype(str)
    df['epoch'] = df['epoch'].astype(str)
    
    # Combine date + epoch into datetime
    df['timestamp'] = pd.to_datetime(df['date'] + ' ' + df['epoch'], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')
    
    # Drop original columns and reorder
    df = df.drop(columns=['date', 'epoch'])
    df = df[['timestamp', 'axis1', 'axis2', 'axis3', 'vm']]
    
    # Set datetime index
    df = df.set_index('timestamp').sort_index()
    
=======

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

>>>>>>> b6db5233171de55b07fe7c81d664e43d4bae2a79
    return df