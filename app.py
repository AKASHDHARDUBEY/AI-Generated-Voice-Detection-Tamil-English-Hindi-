from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import torch
from transformers import AutoFeatureExtractor, AutoModelForAudioClassification
from utils.audio_utils import decode_audio

load_dotenv()

API_KEY = os.getenv("API_KEY")
SUPPORTED_LANGUAGES = ["Tamil", "English", "Hindi", "Malayalam", "Telugu"]

app = FastAPI(title="Voice Detection API")

feature_extractor = AutoFeatureExtractor.from_pretrained("model/")
model = AutoModelForAudioClassification.from_pretrained("model/")

class VoiceRequest(BaseModel):
    language: str
    audioFormat: str
    audioBase64: str

@app.post("/api/voice-detection")
def detect_voice(req: VoiceRequest, x_api_key: str = Header(None)):

    # Validate API key
    if x_api_key != API_KEY:
        return {"status": "error", "message": "Invalid API key or malformed request"}

    # Validate language
    if req.language not in SUPPORTED_LANGUAGES:
        return {"status": "error", "message": f"Unsupported language. Supported: {SUPPORTED_LANGUAGES}"}

    # Validate audio format
    if req.audioFormat.lower() != "mp3":
        return {"status": "error", "message": "Only mp3 format is supported"}

    try:
        y, sr = decode_audio(req.audioBase64)
    except Exception as e:
        return {"status": "error", "message": f"Error processing audio: {str(e)}"}

    inputs = feature_extractor(y, sampling_rate=sr, return_tensors="pt")

    with torch.no_grad():
        logits = model(**inputs).logits
        probs = torch.softmax(logits, dim=-1)
        confidence, pred = torch.max(probs, dim=-1)

    label = "AI_GENERATED" if pred.item() == 1 else "HUMAN"

    if label == "AI_GENERATED":
        explanation = "Synthetic acoustic artifacts and unnatural pitch patterns detected"
    else:
        explanation = "Natural human voice patterns and organic speech variations detected"

    return {
        "status": "success",
        "language": req.language,
        "classification": label,
        "confidenceScore": round(confidence.item(), 2),
        "explanation": explanation
    }
