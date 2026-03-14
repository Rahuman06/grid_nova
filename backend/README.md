# SOLAR PREDICTION BACKEND (GRIDNOVA)

This backend manages the solar generation prediction model.

## 📁 STRUCTURE
- `data/Raw_data.csv`: Historical weather & solar generation data.
- `data_preprocessing.py`: Cleans and featurizes the raw data.
- `train_solar_model.py`: Trains the Random Forest model and saves it as `solar_model.pkl`.
- `inference.py`: Provides solar predictions based on weather input.

## 🚀 HOW TO CHECK IF IT'S WORKING

### 1️⃣ Run a direct prediction
To test the model with current settings, run this command in your terminal:
```bash
python backend/inference.py
```
**Expected Output:** 
You should see: `Predicted Solar Generation: [30.867...]` (or similar value).

### 2️⃣ Verify Model Training
If you want to retrain the model or see accuracy metrics:
```bash
python backend/train_solar_model.py
```
**Expected Output:** 
You will see `MAE` (Mean Absolute Error) and `RMSE` metrics.

### 3️⃣ Preprocessing
To clean your raw data again:
```bash
python backend/data_preprocessing.py
```
