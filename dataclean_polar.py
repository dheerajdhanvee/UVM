import pandas as pd
from datetime import datetime, timedelta
<<<<<<< HEAD
import os

def process_polar_files(filepath, sheet_name=None):
    """
    Reads a Polar CSV or Excel file and returns a processed DataFrame with proper datatypes
    and a timestamp column starting from start_time incremented by 1 second.
    """
    # Detect file type
    ext = os.path.splitext(filepath)[-1].lower()
    if ext in ['.xls', '.xlsx']:
        df = pd.read_excel(filepath, sheet_name=sheet_name)
    elif ext == '.csv':
        # df = pd.read_csv(filepath)
        df = pd.read_csv(filepath, low_memory=False)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

    # Extract metadata
    my_date = df['Date'][0]
    start_time = df['Start time'][0]
    duration = df['Duration'][0]
    # sampling_rate = df['Name'][2]

    # Extract HR data
    hr_data = df['Date'][2:].values.astype(str)
    hr_timestamps = df['Sport'][2:].values.astype(str)

    # Build DataFrame
    final_df = pd.DataFrame({
        "Date": [my_date] * len(hr_data),
        "start_time": [start_time] * len(hr_data),
        "duration": [duration] * len(hr_data),
        # "sampling_rate": [sampling_rate] * len(hr_data),
        "absolute_timestamps": hr_timestamps,
        "HR": hr_data
    })

    # Convert Date to datetime.date
    final_df['Date'] = pd.to_datetime(final_df['Date'], format='%d-%m-%Y', errors="coerce").dt.date

    # Convert time fields to datetime.time safely
    for col in ['start_time', 'duration', 'absolute_timestamps']:
        final_df[col] = pd.to_datetime(final_df[col], format="%H:%M:%S", errors="coerce").dt.time

    # Numeric conversions
    # final_df['sampling_rate'] = pd.to_numeric(final_df['sampling_rate'], errors="coerce", downcast="integer")
    final_df['HR'] = pd.to_numeric(final_df['HR'], errors="coerce")

    # Create timestamp column
    base_datetime = datetime.combine(final_df.loc[0, 'Date'], final_df.loc[0, 'start_time'])
    timestamps = [base_datetime + timedelta(seconds=i) for i in range(len(final_df))]
    final_df['timestamp'] = timestamps

    # Reorder and rename
    final_df = final_df[[
        "Date",
        "absolute_timestamps",
        "timestamp",
        "start_time",
        "duration",
        # "sampling_rate",
        "HR"
    ]].rename(columns={'HR': "polar_hr"})

    # Set index
    final_df = final_df.set_index('timestamp').sort_index()
    final_df= final_df[["polar_hr"]]

=======

def process_polar_file(filepath):
    """
    Reads a Polar CSV file and returns a processed DataFrame with proper datatypes
    and a timestamp column starting from start_time incremented by 1 second.
    """
    # Extract meta info from header rows
    # df = pd.read_csv(filepath)
    df = pd.read_csv(filepath, low_memory=False)

    my_date = df['Date'][0]
    start_time = df['Start time'][0]
    duration = df['Duration'][0]
    sampling_rate = df['Name'][2]

    # Extract HR and timestamps (skip first two rows)
    hr_data = df['Date'][2:].values.astype(str)
    hr_timestamps = df['Sport'][2:].values.astype(str)

    # Build flat dict for DataFrame
    my_dict = {
        "Date": [my_date] * len(hr_data),
        "start_time": [start_time] * len(hr_data),
        "duration": [duration] * len(hr_data),
        "sampling_rate": [sampling_rate] * len(hr_data),
        "absolute_timestamps": hr_timestamps,
        "HR": hr_data
    }

    final_df = pd.DataFrame(my_dict)

    # # Convert types
    final_df['Date'] = pd.to_datetime(final_df['Date'], format='%d-%m-%Y')
    final_df['start_time'] = final_df['start_time'].apply(lambda x: datetime.strptime(x, "%H:%M:%S").time())
    final_df['duration'] = final_df['duration'].apply(lambda x: datetime.strptime(x, "%H:%M:%S").time())
    final_df['sampling_rate'] = final_df['sampling_rate'].astype(int)
    final_df['HR'] = final_df['HR'].astype(float)
    final_df['absolute_timestamps'] = final_df['absolute_timestamps'].apply(lambda x: datetime.strptime(x, "%H:%M:%S").time())

    # # Create timestamp column starting at start_time, incrementing by 1 second per row
    base_datetime = datetime.combine(final_df.loc[0, 'Date'], final_df.loc[0, 'start_time'])
    timestamps = [base_datetime + timedelta(seconds=i) for i in range(len(final_df))]
    final_df['timestamp']= timestamps


    final_df = final_df[[
    "Date",
    "absolute_timestamps",
    "timestamp",
    "start_time",
    "duration",
    "sampling_rate",
    "HR"
            ]]
    
    final_df.rename(columns={'HR': "Polar_HR"}, inplace= True)
    final_df = final_df.set_index('timestamp').sort_index()
    # # final_df= final_df[['timestamp', 'HR']]
>>>>>>> b6db5233171de55b07fe7c81d664e43d4bae2a79

    return final_df