import pandas as pd
import joblib
import os
import datetime

def predict_solar(input_data):
    base_path = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_path, 'solar_model.pkl')
    
    if not os.path.exists(model_path):
        return "Error: Model file not found. Please train the model first."
    
    model = joblib.load(model_path)
    
    # input_data should be a list of dictionaries or a DataFrame
    df = pd.DataFrame(input_data)
    
    # Ensure all required features are present
    required_features = ['Temperature', 'WindSpeed', 'Radiation', 'hour', 'day_of_week', 'month']
    for feature in required_features:
        if feature not in df.columns:
            return f"Error: Missing feature '{feature}' in input data."
            
    predictions = model.predict(df[required_features])
    return predictions.tolist()

if __name__ == "__main__":
    # Sample prediction for the next hour
    now = datetime.datetime.now()
    sample_input = [{
        'Temperature': 25.0,
        'WindSpeed': 5.0,
        'Radiation': 800.0,
        'hour': now.hour,
        'day_of_week': now.weekday(),
        'month': now.month
    }]
    
    print("Running sample prediction...")
    prediction = predict_solar(sample_input)
    print(f"Predicted Solar Generation: {prediction}")
