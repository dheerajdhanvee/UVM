import os
from dataclean_activepal import process_activepal_files
from dataclean_applewatch import process_apple_files
from dataclean_polar import process_polar_files


def process_files(data_path):
    
   
   for participant_folder in os.listdir(data_path):
    participant_path = os.path.join(data_path, participant_folder)

    if not os.path.isdir(participant_path):
        continue

    processed_folder = os.path.join(participant_path, "ProcessedData")
    os.makedirs(processed_folder, exist_ok=True)

    for data_folder in os.listdir(participant_path):

        if data_folder.startswith('.'):
            continue

        # Include Polar in the detection
        if not ("Apple" in data_folder or "Acti" in data_folder or "Polar" in data_folder):
            continue

        data_folder_path = os.path.join(participant_path, data_folder)

        if not os.path.isdir(data_folder_path):
            continue

        for file in os.listdir(data_folder_path):

            if file.startswith('.'):
                continue

            file_path = os.path.join(data_folder_path, file)

            try:
                if "Apple" in data_folder:
                    df_hr, df_stepcount = process_apple_files(file_path)
                    df_hr.to_csv(os.path.join(processed_folder, f"apple_hr_{file}"))
                    df_stepcount.to_csv(os.path.join(processed_folder, f"apple_steps_{file}"))

                elif "Acti" in data_folder:
                    df_acti = process_activepal_files(file_path)
                    df_acti.to_csv(os.path.join(processed_folder, f"activpal_{file}"))

                elif "Polar" in data_folder:
                    # Process Polar files
                    df_polar= process_polar_files(file_path)
                    base_name = os.path.splitext(file)[0]   # removes .CSV / .csv / .XLSX etc.
                    out_name = f"polar_hr_{base_name}.csv"
                    df_polar.to_csv(os.path.join(processed_folder, out_name))

            except Exception as e:
                print(
                    f"\n❌ ERROR"
                    f"\n  Participant : {participant_folder}"
                    f"\n  Sensor      : {data_folder}"
                    f"\n  File        : {file}"
                    f"\n  Reason      : {e}\n"
                )