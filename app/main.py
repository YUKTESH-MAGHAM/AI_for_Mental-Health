from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

# Initialize FastAPI app
app = FastAPI(title="AI Mental Health Companion API")

# Load emotion detection model
print("Loading emotion model... please wait ⏳")
emotion_analyzer = pipeline("text-classification", 
                            model="bhadresh-savani/bert-base-uncased-emotion")
print("Model loaded successfully ✅")

# Request schema
class UserInput(BaseModel):
    text: str

# Route to check if API is running
@app.get("/")
def read_root():
    return {"message": "AI Mental Health Companion API is running"}

# Route to analyze emotion
@app.post("/analyze")
def analyze_emotion(data: UserInput):
    result = emotion_analyzer(data.text)
    top_emotion = result[0]['label']
    confidence = round(result[0]['score'], 3)
    return {"emotion": top_emotion, "confidence": confidence}
