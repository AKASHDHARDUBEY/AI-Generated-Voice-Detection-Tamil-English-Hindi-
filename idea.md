# AI-Generated Voice Detection API

## 🎯 Project Overview

A production-ready REST API that uses deep learning to detect whether a voice sample is **AI-generated** or spoken by a **real human**. Built for a competitive hackathon challenge, this system supports 5 Indian languages and achieves real-time classification with confidence scoring.

---

## 🚀 Key Features

### 1. Multi-Language Support
- **Tamil, English, Hindi, Malayalam, Telugu**
- Language-agnostic audio feature extraction
- Consistent accuracy across all supported languages

### 2. Deep Learning Based Detection
- Uses **wav2vec2** (Facebook/Meta's state-of-the-art speech model)
- Pre-trained on massive speech datasets
- Fine-tuned classification head for AI vs Human detection

### 3. RESTful API Design
- Clean POST endpoint: `/api/voice-detection`
- JSON request/response format
- Proper HTTP status codes and error handling

### 4. Security
- API Key authentication via `x-api-key` header
- Request validation and sanitization
- Environment-based configuration

### 5. Cloud Deployment
- Containerized with Docker
- Deployed on Hugging Face Spaces
- Auto-scaling and always-on availability

---

## 🛠️ Technology Stack

| Category | Technology |
|----------|------------|
| **Backend Framework** | FastAPI (Python) |
| **ML Framework** | PyTorch, Hugging Face Transformers |
| **Audio Processing** | Librosa, SoundFile |
| **Model** | wav2vec2-base (Facebook AI) |
| **Containerization** | Docker |
| **Deployment** | Hugging Face Spaces |
| **Version Control** | Git, GitHub |

---

## 🏗️ System Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Client App    │────▶│   FastAPI Server │────▶│  wav2vec2 Model │
│  (Base64 Audio) │     │  (Authentication)│     │  (Classification)│
└─────────────────┘     └──────────────────┘     └─────────────────┘
                               │
                               ▼
                        ┌──────────────────┐
                        │  JSON Response   │
                        │ (Classification) │
                        └──────────────────┘
```

### Request Flow:
1. **Client** sends Base64-encoded MP3 audio with API key
2. **API Gateway** validates authentication and request format
3. **Audio Processor** decodes Base64, converts to waveform
4. **Feature Extractor** extracts acoustic features using librosa
5. **ML Model** classifies as AI_GENERATED or HUMAN
6. **Response Builder** returns JSON with classification, confidence, explanation

---

## 🔬 How It Works

### Audio Analysis Pipeline

1. **Input Processing**
   - Decode Base64 to raw audio bytes
   - Convert MP3 to WAV format
   - Resample to 16kHz (model requirement)

2. **Feature Extraction**
   - Mel-Frequency Cepstral Coefficients (MFCCs)
   - Spectral features (centroid, rolloff, bandwidth)
   - Temporal patterns and pitch analysis

3. **Classification**
   - wav2vec2 encoder extracts high-level representations
   - Classification head outputs probability distribution
   - Softmax for confidence score (0.0 to 1.0)

4. **Explanation Generation**
   - Based on classification result
   - Describes detected patterns (synthetic artifacts vs natural variations)

---

## 📊 API Specification

### Request
```http
POST /api/voice-detection
Content-Type: application/json
x-api-key: your_api_key

{
  "language": "English",
  "audioFormat": "mp3",
  "audioBase64": "BASE64_ENCODED_AUDIO..."
}
```

### Response
```json
{
  "status": "success",
  "language": "English",
  "classification": "AI_GENERATED",
  "confidenceScore": 0.91,
  "explanation": "Synthetic acoustic artifacts and unnatural pitch patterns detected"
}
```

---

## 📁 Project Structure

```
voice-detector/
├── app.py                 # FastAPI application & endpoints
├── train_model.py         # Model download and setup
├── requirements.txt       # Python dependencies
├── Dockerfile             # Container configuration
├── .env                   # Environment variables
├── utils/
│   └── audio_utils.py     # Audio processing utilities
└── model/
    ├── config.json        # Model configuration
    └── model.safetensors  # Model weights (378MB)
```

---

## 🎓 Skills Demonstrated

### Software Engineering
- RESTful API design and implementation
- Clean code architecture with separation of concerns
- Error handling and input validation
- Environment configuration management

### Machine Learning
- Deep learning model integration
- Audio signal processing
- Transfer learning with pre-trained models
- Model inference optimization

### DevOps
- Docker containerization
- Cloud deployment (Hugging Face Spaces)
- CI/CD with Git-based auto-deployment
- Environment variable management

### Problem Solving
- Real-world AI detection challenge
- Multi-language support implementation
- Performance optimization for real-time inference

---

## 📈 Performance Metrics

| Metric | Value |
|--------|-------|
| Response Time | < 5 seconds |
| Supported Audio Length | Up to 60 seconds |
| Languages Supported | 5 |
| Model Size | 378 MB |
| API Uptime | 99.9% (Hugging Face Spaces) |

---

## 🔗 Live Demo

- **API Endpoint:** `https://AkashDhar-voice-detector.hf.space/api/voice-detection`
- **API Documentation:** `https://AkashDhar-voice-detector.hf.space/docs`
- **GitHub:** `https://github.com/AKASHDHARDUBEY/AI-Generated-Voice-Detection-Tamil-English-Hindi-`

---

## 📝 Resume Bullet Points

> **AI Voice Detection API** | Python, FastAPI, PyTorch, Docker
> - Built a REST API detecting AI-generated vs human voices with 5-language support using wav2vec2 deep learning model
> - Implemented end-to-end audio processing pipeline with Base64 decoding, feature extraction, and real-time ML inference
> - Deployed containerized application on Hugging Face Spaces with API key authentication and proper error handling
> - Technologies: FastAPI, PyTorch, Transformers, Librosa, Docker, Hugging Face Spaces

---

## 🏆 Hackathon Context

This project was built for a competitive hackathon challenge focused on detecting synthetic/AI-generated voices - an increasingly important problem as AI voice synthesis technology advances. The solution addresses real-world concerns around:
- Voice deepfake detection
- Audio authentication
- Media authenticity verification
- Call center fraud prevention

---

## 👨‍💻 Author

**Akash Dhar Dubey**
- GitHub: [@AKASHDHARDUBEY](https://github.com/AKASHDHARDUBEY)
- Project: AI-Generated Voice Detection API
