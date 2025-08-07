import pandas as pd
from dateutil import parser

def process_gps_files(filepath):
    df = pd.read_csv(filepath)

    # Ensure date and time are strings
    df['UTC DATE'] = df['UTC DATE'].astype(str)
    df['UTC TIME'] = df['UTC TIME'].astype(str)

    # Combine date and time into single string
    datetime_strs = df['UTC DATE'] + ' ' + df['UTC TIME']

    # Use parser to handle multiple formats
    df['timestamp'] = datetime_strs.apply(parser.parse)

    # Reorder or keep only needed columns
    keep_cols = ['timestamp', 'INDEX', 'TRACK ID', 'VALID', 'UTC DATE', 'UTC TIME',
                 'LOCAL DATE', 'LOCAL TIME', 'MS', 'LATITUDE', 'N/S', 'LONGITUDE',
                 'E/W', 'ALTITUDE', 'SPEED', 'HEADING', 'G-X', 'G-Y', 'G-Z']
    df = df[[col for col in keep_cols if col in df.columns]]
    df = df.set_index('timestamp').sort_index()

    return df