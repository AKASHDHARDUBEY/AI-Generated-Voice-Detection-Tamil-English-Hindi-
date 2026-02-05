# AI Voice Detection API

REST API to detect whether a voice sample is AI-generated or Human.

## Supported Languages
- Tamil
- English
- Hindi
- Malayalam
- Telugu

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Download model
python train_model.py

# Run locally
uvicorn app:app --reload --port 8000
```

## API Endpoint

**POST** `/api/voice-detection`

### Headers
```
Content-Type: application/json
x-api-key: voice2026key
```

### Request Body
```json
{
  "language": "English",
  "audioFormat": "mp3",
  "audioBase64": "BASE64_ENCODED_AUDIO"
}
```

### Response
```json
{
  "status": "success",
  "language": "English",
  "classification": "AI_GENERATED",
  "confidenceScore": 0.91,
  "explanation": "Synthetic acoustic artifacts detected"
}
```

## 🚀 Live Demo

**API Endpoint:** `https://AkashDhar-voice-detector.hf.space/api/voice-detection`

**API Docs:** `https://AkashDhar-voice-detector.hf.space/docs`

---

## Deployment (Hugging Face Spaces) ✅

1. Push to GitHub
2. Create a new Space at https://huggingface.co/spaces
3. Select **Docker** SDK
4. Connect GitHub repository
5. Add secret: `API_KEY=voice2026key`
6. Auto-deploys on push!

**Live URL:** `https://AkashDhar-voice-detector.hf.space`

---

## Deployment (Render)

1. Push to GitHub
2. Connect to Render
3. Set environment variable: `API_KEY=voice2026key`
4. Build command: `pip install -r requirements.txt && python train_model.py`
5. Start command: `uvicorn app:app --host 0.0.0.0 --port 10000`

---

## Tech Stack

- **Framework:** FastAPI
- **ML Model:** wav2vec2-base (Facebook AI)
- **Audio Processing:** Librosa, SoundFile
- **Deployment:** Docker, Hugging Face Spaces
- **Languages:** Python
