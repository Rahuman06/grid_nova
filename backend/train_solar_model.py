import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
import os

def train_model(data_file, model_file):
    print(f"Training model using {data_file}...")
    
    # Load data
    df = pd.read_csv(data_file)
    
    # Define features and target
    features = ['Temperature', 'WindSpeed', 'Radiation', 'hour', 'day_of_week', 'month']
    target = 'SolarGeneration'
    
    X = df[features]
    y = df[target]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialize and train model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate model
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    
    print(f"Model Evaluation:")
    print(f"MAE: {mae:.4f}")
    print(f"RMSE: {rmse:.4f}")
    
    # Save model
    joblib.dump(model, model_file)
    print(f"Model saved to {model_file}")
    return model

if __name__ == "__main__":
    base_path = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_path, 'data', 'clean_data.csv')
    model_path = os.path.join(base_path, 'solar_model.pkl')
    
    if os.path.exists(data_path):
        train_model(data_path, model_path)
    else:
        print(f"Error: {data_path} not found. Run data_preprocessing.py first.")
