import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_demand_data(output_file, days=30):
    print(f"Generating synthetic demand data for {days} days...")
    
    start_date = datetime(2024, 1, 1)
    data = []
    
    for i in range(days * 24):
        current_time = start_date + timedelta(hours=i)
        hour = current_time.hour
        day_of_week = current_time.weekday() # 0-6 (Monday-Sunday)
        
        # Simple demand model: 
        # Base demand: 50
        # Peak hours (8-10, 18-21): +30
        # Weekend: -10
        # Random noise: +/- 5
        
        base_demand = 50
        peak_adjustment = 30 if (8 <= hour <= 10 or 18 <= hour <= 21) else 0
        weekend_adjustment = -10 if day_of_week >= 5 else 0
        noise = np.random.uniform(-5, 5)
        
        demand = base_demand + peak_adjustment + weekend_adjustment + noise
        
        data.append({
            'Timestamp': current_time.strftime('%Y-%m-%d %H:%M:%S'),
            'Hour': hour,
            'Day': day_of_week,
            'HistoricalDemand': round(demand, 2)
        })
    
    df = pd.DataFrame(data)
    df.to_csv(output_file, index=False)
    print(f"Data saved to {output_file}")

if __name__ == "__main__":
    base_path = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_path, 'data')
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        
    output_path = os.path.join(data_dir, 'demand_data.csv')
    generate_demand_data(output_path)
