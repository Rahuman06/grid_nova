import joblib
import os
from pathlib import Path

base_path = Path(__file__).parent.absolute()
solar_path = base_path / 'solar_model.pkl'
demand_path = base_path / 'demand_model.pkl'

print(f"Testing Solar Model: {solar_path}")
try:
    model = joblib.load(str(solar_path))
    print("Solar Model loaded successfully")
except Exception as e:
    print(f"Solar Model Load Failed: {e}")
    import traceback
    traceback.print_exc()

print(f"Testing Demand Model: {demand_path}")
try:
    model = joblib.load(str(demand_path))
    print("Demand Model loaded successfully")
except Exception as e:
    print(f"Demand Model Load Failed: {e}")
    import traceback
    traceback.print_exc()
