from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Optional
from engine import EnergyEngine
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import pandas as pd
import io

app = FastAPI(title="Energy Management System API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = EnergyEngine()

class WeatherInput(BaseModel):
    Temperature: float
    WindSpeed: float
    Radiation: float

class ChatInput(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the Energy Management System API"}

@app.get("/predict")
def get_prediction(temp: Optional[float] = 25.0, wind: Optional[float] = 5.0, rad: Optional[float] = 500.0):
    try:
        weather = {
            'Temperature': temp,
            'WindSpeed': wind,
            'Radiation': rad
        }
        results = engine.run_full_cycle(current_weather=weather)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/predict")
def post_prediction(weather: WeatherInput):
    try:
        results = engine.run_full_cycle(current_weather=weather.dict())
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat")
def post_chat(chat: ChatInput):
    try:
        response = engine.chat_with_model(chat.message)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/upload-dataset")
async def upload_dataset(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        results = engine.process_dataset(df)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process dataset: {str(e)}")

@app.get("/health")
def health_check():
    return {"status": "healthy", "port": 9002}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9002)
