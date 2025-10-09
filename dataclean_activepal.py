import pandas as pd
def process_activepal_files(file_path):
    """
    Processes an ActivPal CSV file robustly:
    - Auto-detects delimiter (;, , or tab)
    - Handles both raw files with metadata (**data**) and clean CSVs
    - Converts 'Time(approx)' to datetime
    - Keeps only StepCount column
    - Sets timestamp as index and sorts
    """

    # Step 1: detect delimiter
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        sample = f.read(4096)
        if 'sep=;' in sample or ';' in sample:
            sep = ';'
        elif '\t' in sample:
            sep = '\t'
        else:
            sep = ','
    print(f"Separator detected: '{sep}'")

    # Step 2: read a few lines to check for metadata markers
    df_meta = pd.read_csv(
        file_path, sep=sep, header=None, nrows=100, engine='python', on_bad_lines='skip'
    )

    # Step 3: detect if file has metadata (**data**) or is already clean
    data_marker_idx = df_meta[df_meta.iloc[:, 0].astype(str).str.strip() == '**data**'].index

    if len(data_marker_idx) > 0:
        # ✅ Case 1: file has metadata
        header_row = data_marker_idx[0] + 1
        df = pd.read_csv(
            file_path,
            sep=sep,
            header=header_row,
            engine='python',
            on_bad_lines='skip'
        )
    else:
        # ✅ Case 2: file is already clean
        df = pd.read_csv(
            file_path,
            sep=sep,
            header=0,
            engine='python',
            on_bad_lines='skip'
        )

    # Step 4: keep only relevant columns
    cols_to_keep = ['Time(approx)', 'StepCount']
    cols_present = [c for c in cols_to_keep if c in df.columns]
    if not cols_present:
        raise ValueError(f"Missing expected columns in {file_path}")
    df = df[cols_present]

    # Step 5: rename columns
    df.rename(columns={'Time(approx)': 'timestamp', 'StepCount': 'ACTIVPAL STEP COUNT'}, inplace=True)

    # Step 6: convert timestamp
    try:
        df['timestamp'] = pd.to_datetime(df['timestamp'], format="%m/%d/%y %H:%M", errors='raise')
    except Exception:
        df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce', infer_datetime_format=True)

    # Step 7: set timestamp as index and sort
    df = df.set_index('timestamp').sort_index()

    # Step 8: keep only step count
    df = df[['ACTIVPAL STEP COUNT']]

    return df