import joblib
import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def test_inference(model_file, data_file):
    print(f"Testing inference with {model_file}...")
    
    # Load model
    model = joblib.load(model_file)
    
    # Load last known data
    df = pd.read_csv(data_file)
    last_row = df.iloc[-1]
    
    current_demand = last_row['HistoricalDemand']
    current_time = datetime.strptime(last_row['Timestamp'], '%Y-%m-%d %H:%M:%S')
    
    predictions = []
    
    temp_demand = current_demand
    for i in range(1, 25):
        next_time = current_time + timedelta(hours=i)
        
        # Prepare input: HistoricalDemand (T), Hour (T+1), Day (T+1)
        # Note: In our simple training, we used current demand to predict next hour demand
        input_data = pd.DataFrame([{
            'HistoricalDemand': temp_demand,
            'Hour': next_time.hour,
            'Day': next_time.weekday()
        }])
        
        pred = model.predict(input_data)[0]
        predictions.append({
            'Hour_Ahead': i,
            'Timestamp': next_time.strftime('%Y-%m-%d %H:%M:%S'),
            'PredictedDemand': round(pred, 2)
        })
        
        # Update historical demand for next iteration auto-regressive prediction
        temp_demand = pred
        
    pred_df = pd.DataFrame(predictions)
    print("\nNext 24 Hours Demand Prediction:")
    print(pred_df)
    return pred_df

if __name__ == "__main__":
    base_path = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_path, 'demand_model.pkl')
    data_path = os.path.join(base_path, 'data', 'demand_data.csv')
    
    if os.path.exists(model_path) and os.path.exists(data_path):
        test_inference(model_path, data_path)
    else:
        print("Error: Model or data not found.")
