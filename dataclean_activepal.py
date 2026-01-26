import pandas as pd

def process_activepal_files(file_path):
    """
    Processes an ActivPAL CSV file robustly:
    - Auto-detects delimiter (;, , tab, or sep= line)
    - Handles raw files with metadata (**data**) or already clean CSVs
    - Converts 'Time(approx)' to datetime
    - Keeps only StepCount column
    - Sets timestamp as index and sorts
    """

    # ----------------------
    # Step 1: detect separator and header row
    # ----------------------
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        first_line = f.readline().strip()

    if first_line.startswith("sep="):
        sep_char = first_line[4:]
        sep = sep_char if sep_char else '\t'  # empty -> tab
        header_row = 1                          # header is second line
    elif ';' in first_line:
        sep = ';'
        header_row = 0
    elif '\t' in first_line:
        sep = '\t'
        header_row = 0
    elif ',' in first_line:
        sep = ','
        header_row = 0
    else:
        sep = '\t'  # fallback
        header_row = 0

    # ----------------------
    # Step 2: read first 100 lines to check for metadata
    # ----------------------
    df_meta = pd.read_csv(
        file_path,
        sep=sep,
        header=None,
        nrows=100,
        engine='python',
        on_bad_lines='skip'
    )

    # ----------------------
    # Step 3: check for metadata (**data**) and adjust header if needed
    # ----------------------
    data_marker_idx = df_meta[df_meta.iloc[:,0].astype(str).str.strip() == '**data**'].index
    if len(data_marker_idx) > 0:
        header_row = data_marker_idx[0] + 1

    # ----------------------
    # Step 4: read full CSV
    # ----------------------
    df = pd.read_csv(
        file_path,
        sep=sep,
        header=header_row,
        engine='python',
        on_bad_lines='skip'
    )

    # ----------------------
    # Step 5: keep only required columns
    # ----------------------
    cols_to_keep = ['Time(approx)', 'StepCount']
    missing_cols = [c for c in cols_to_keep if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing expected columns {missing_cols} in {file_path}")

    df = df[cols_to_keep].copy()
    df.rename(columns={'Time(approx)': 'timestamp', 'StepCount': 'activpal_step_count'}, inplace=True)

    # ----------------------
    # Step 6: parse timestamp
    # # ----------------------
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    # df['timestamp'] = pd.to_datetime(df['timestamp'], format='%Y-%m-%d %H:%M:%S', errors='coerce')
    # df = df.dropna(subset=['timestamp'])

    # ----------------------
    # Step 7: set index, sort, drop duplicates
    # ----------------------
    df = df.set_index('timestamp').sort_index()
    df = df[~df.index.duplicated(keep='first')]

    # ----------------------
    # Step 8: return only step count
    # ----------------------
    return df[['activpal_step_count']]
