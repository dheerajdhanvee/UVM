import pandas as pd
from dateutil import parser
<<<<<<< HEAD
import os

def process_gps_files(filepath, sheet_name=None):
    print(f"File name is : f{filepath}")
    # Load file
    ext = os.path.splitext(filepath)[-1].lower()
    if ext in ['.xls', '.xlsx']:
        # If sheet_name not provided, pick first sheet
        df = pd.read_excel(filepath, sheet_name=sheet_name or 0)
    elif ext == '.csv':
        df = pd.read_csv(filepath)
    else:
        raise ValueError(f"Unsupported file type: {ext}")


    # Ensure date and time are strings
    # df['UTC DATE'] = df['UTC DATE'].astype(str)
    # df['UTC TIME'] = df['UTC TIME'].astype(str)

    # Combine date and time into single string
    df["LOCAL DATE"] = df["LOCAL DATE"].dt.strftime("%Y-%m-%d")
    df["LOCAL TIME"] = df["LOCAL TIME"].astype(str)  # or use .dt.strftime("%H:%M:%S")

    datetime_strs = df['LOCAL DATE'] + ' ' + df['LOCAL TIME']
=======

def process_gps_files(filepath):
    df = pd.read_csv(filepath)

    # Ensure date and time are strings
    df['UTC DATE'] = df['UTC DATE'].astype(str)
    df['UTC TIME'] = df['UTC TIME'].astype(str)

    # Combine date and time into single string
    datetime_strs = df['UTC DATE'] + ' ' + df['UTC TIME']
>>>>>>> b6db5233171de55b07fe7c81d664e43d4bae2a79

    # Use parser to handle multiple formats
    df['timestamp'] = datetime_strs.apply(parser.parse)

<<<<<<< HEAD
    # Keep only needed columns (in order)
    # keep_cols = [
    #     'timestamp', 'INDEX', 'TRACK ID', 'VALID', 
    #     'LOCAL DATE', 'LOCAL TIME',  'MS', 'LATITUDE', 
    #     'N/S', 'LONGITUDE','E/W', 'ALTITUDE', 'SPEED', 
    #     'HEADING', 'G-X', 'G-Y', 'G-Z'
    # ]

    keep_cols = [
        'timestamp', 'INDEX', 'TRACK ID', 'VALID', 
         'MS', 'LATITUDE', 
        'N/S', 'LONGITUDE','E/W', 'ALTITUDE', 'SPEED', 
        'HEADING', 'G-X', 'G-Y', 'G-Z'
    ]

    # keep_cols = [
    #     'timestamp', 'INDEX', 'TRACK ID', 'VALID', 
    #     'UTC DATE', 'UTC TIME',  'MS', 'LATITUDE', 
    #     'N/S', 'LONGITUDE','E/W', 'ALTITUDE', 'SPEED', 
    #     'HEADING', 'G-X', 'G-Y', 'G-Z'
    # ]


    df = df[[col for col in keep_cols if col in df.columns]]

    # Sort by timestamp
=======
    # Reorder or keep only needed columns
    keep_cols = ['timestamp', 'INDEX', 'TRACK ID', 'VALID', 'UTC DATE', 'UTC TIME',
                 'LOCAL DATE', 'LOCAL TIME', 'MS', 'LATITUDE', 'N/S', 'LONGITUDE',
                 'E/W', 'ALTITUDE', 'SPEED', 'HEADING', 'G-X', 'G-Y', 'G-Z']
    df = df[[col for col in keep_cols if col in df.columns]]
>>>>>>> b6db5233171de55b07fe7c81d664e43d4bae2a79
    df = df.set_index('timestamp').sort_index()

    return df