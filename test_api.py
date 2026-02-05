#!/usr/bin/env python3
"""
Test script for Voice Detection API
Usage: python test_api.py <audio_file.mp3>
"""

import base64
import requests
import sys

API_URL = "http://127.0.0.1:8000/api/voice-detection"
API_KEY = "voice2026key"

def test_api(audio_file, language="English"):
    # Read and encode audio file
    with open(audio_file, "rb") as f:
        audio_base64 = base64.b64encode(f.read()).decode("utf-8")
    
    # Prepare request
    headers = {
        "Content-Type": "application/json",
        "x-api-key": API_KEY
    }
    
    payload = {
        "language": language,
        "audioFormat": "mp3",
        "audioBase64": audio_base64
    }
    
    # Make request
    print(f"Testing with: {audio_file}")
    print(f"Language: {language}")
    print("Sending request...")
    
    response = requests.post(API_URL, json=payload, headers=headers)
    result = response.json()
    
    print("\n=== RESULT ===")
    print(f"Status: {result.get('status')}")
    print(f"Classification: {result.get('classification')}")
    print(f"Confidence: {result.get('confidenceScore')}")
    print(f"Explanation: {result.get('explanation')}")
    
    return result

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_api.py <audio_file.mp3> [language]")
        print("Languages: Tamil, English, Hindi, Malayalam, Telugu")
        sys.exit(1)
    
    audio_file = sys.argv[1]
    language = sys.argv[2] if len(sys.argv) > 2 else "English"
    
    test_api(audio_file, language)
