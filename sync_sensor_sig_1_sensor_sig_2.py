import os
import pandas as pd

from resample_data import get_resampled_data
from sync_data import get_sync_data


def sync_sensor_sig_1_sensor_sig_2(
    base_data_path,
    sensor_sig_1='apple_steps',
    sensor_sig_2='activpal',
    frequency='1min'
):
    for participant in os.listdir(base_data_path):

        if participant.startswith('.'):
            continue

        participant_path = os.path.join(base_data_path, participant)
        processed_path = os.path.join(participant_path, "ProcessedData")

        if not os.path.exists(processed_path):
            continue

        try:
            # ---- Locate files
            sig1_files = [
                f for f in os.listdir(processed_path)
                if f.startswith(sensor_sig_1) and f.endswith('.csv')
            ]
            sig2_files = [
                f for f in os.listdir(processed_path)
                if f.startswith(sensor_sig_2) and f.endswith('.csv')
            ]

            if not sig1_files or not sig2_files:
                print(f"One of the files not found for participant : {participant}")

                continue

            # ---- Read + concat sensor 1
            sig1_dfs = []
            for f in sig1_files:
                df = pd.read_csv(
                    os.path.join(processed_path, f),
                    index_col=0,
                    parse_dates=True
                )
                if not df.empty:
                    df.index = pd.to_datetime(df.index)
                    sig1_dfs.append(df)

            if not sig1_dfs:
                raise ValueError(f"No valid {sensor_sig_1} data")

            df_sig1 = pd.concat(sig1_dfs).sort_index()

            # ---- Read + concat sensor 2
            sig2_dfs = []
            for f in sig2_files:
                df = pd.read_csv(
                    os.path.join(processed_path, f),
                    index_col=0,
                    parse_dates=True
                )
                if not df.empty:
                    df.index = pd.to_datetime(df.index)
                    sig2_dfs.append(df)

            if not sig2_dfs:
                raise ValueError(f"No valid {sensor_sig_2} data")

            df_sig2 = pd.concat(sig2_dfs).sort_index()

            # ---- Resample
            df_sig1_resampled = get_resampled_data(df_sig1, frequency=frequency)
            df_sig2_resampled = get_resampled_data(df_sig2, frequency=frequency)

            # ---- Sync
            df_synced = get_sync_data(
                {
                    sensor_sig_1: df_sig1_resampled,
                    sensor_sig_2: df_sig2_resampled
                },
                freq=frequency
            )

            # ---- Save
            out_path = os.path.join(
                processed_path,
                f"{participant}_{sensor_sig_1}_{sensor_sig_2}_synced.csv"
            )
            df_synced.to_csv(out_path, index= True)

            print(f"✅ Synced data saved for {participant}")

        except Exception as e:
            print(
                f"\n❌ ERROR during syncing"
                f"\n  Participant : {participant}"
                f"\n  Reason      : {e}\n"
            )

    
    return df_synced