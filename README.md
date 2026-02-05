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

## Deployment (Render)

1. Push to GitHub
2. Connect to Render
3. Set environment variable: `API_KEY=voice2026key`
4. Start command: `uvicorn app:app --host 0.0.0.0 --port 10000`
