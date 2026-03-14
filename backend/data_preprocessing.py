import pandas as pd
import numpy as np
import os

def preprocess_data(input_file, output_file):
    print(f"Preprocessing {input_file}...")
    
    # Load data
    df = pd.read_csv(input_file)
    
    # Clean missing values
    df = df.dropna()
    
    # Convert timestamp format
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    
    # Create time-based features
    df['hour'] = df['Timestamp'].dt.hour
    df['day_of_week'] = df['Timestamp'].dt.dayofweek
    df['month'] = df['Timestamp'].dt.month
    
    # Save processed data
    df.to_csv(output_file, index=False)
    print(f"Cleaned data saved to {output_file}")
    return df

if __name__ == "__main__":
    base_path = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(base_path, 'data', 'raw_data.csv')
    output_path = os.path.join(base_path, 'data', 'clean_data.csv')
    
    if os.path.exists(input_path):
        preprocess_data(input_path, output_path)
    else:
        print(f"Error: {input_path} not found.")
