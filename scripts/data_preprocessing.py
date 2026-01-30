import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

def preprocess_data(file_path, save_path):
    """
    Preprocesses the CICIDS2017 dataset:
    - Strips whitespace from column names.
    - Handles missing or infinite values.
    - Normalizes numeric features.
    - Saves the processed dataset.
    """
    print("Loading dataset...")
    # Read the CSV in chunks to handle memory issues
    chunk_size = 100000  # Adjust based on your system's memory
    chunks = []
    for chunk in pd.read_csv(file_path, chunksize=chunk_size):
        print(f"Processing chunk with shape: {chunk.shape}")
        # Strip whitespace from column names
        chunk.columns = chunk.columns.str.strip()

        # Check if 'Label' column exists
        if 'Label' not in chunk.columns:
            raise KeyError("'Label' column or equivalent not found in the dataset.")

        # Convert labels: BENIGN = 0, Attack = 1
        chunk['Label'] = chunk['Label'].apply(lambda x: 1 if x != 'BENIGN' else 0)

        # Drop unnecessary columns
        columns_to_drop = ['Flow ID', ' Source IP', ' Destination IP', ' Timestamp']
        chunk = chunk.drop(columns=[col for col in columns_to_drop if col in chunk.columns], errors='ignore')

        # Replace infinite values and drop rows with missing values
        chunk = chunk.replace([np.inf, -np.inf], np.nan).dropna()

        # Append the cleaned chunk
        chunks.append(chunk)

    # Concatenate all chunks into a single DataFrame
    print("Combining all chunks...")
    df = pd.concat(chunks, ignore_index=True)

    # Normalize numeric columns
    print("Normalizing numeric columns...")
    features = df.drop('Label', axis=1)
    scaler = MinMaxScaler()
    scaled_features = scaler.fit_transform(features)
    df_scaled = pd.DataFrame(scaled_features, columns=features.columns)
    df_scaled['Label'] = df['Label']

    # Save the preprocessed data
    print(f"Saving preprocessed data to {save_path}...")
    df_scaled.to_csv(save_path, index=False)
    print(f"Processed dataset saved successfully to {save_path}")

# Run the preprocessing
try:
    preprocess_data("data/raw/CICIDS2017.csv", "data/processed/CICIDS2017_processed.csv")
except Exception as e:
    print(f"Error during preprocessing: {e}")
