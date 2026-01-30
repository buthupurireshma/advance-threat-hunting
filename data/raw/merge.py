import pandas as pd
import os

# Folder containing all raw CSV files
raw_data_folder = "data/raw/"
output_file = "data/raw/CICIDS2017.csv"

# List all CSV files
csv_files = [f for f in os.listdir(raw_data_folder) if f.endswith('.csv')]

# Combine all files
df_list = []
for file in csv_files:
    file_path = os.path.join(raw_data_folder, file)
    df = pd.read_csv(file_path)
    df_list.append(df)

# Concatenate all DataFrames
merged_df = pd.concat(df_list, ignore_index=True)

# Save the merged dataset
merged_df.to_csv(output_file, index=False)
print(f"Merged dataset saved to {output_file}")
