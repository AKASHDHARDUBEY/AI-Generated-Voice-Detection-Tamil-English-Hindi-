import base64
import librosa
import numpy as np
import io
import tempfile
import os

def decode_audio(base64_audio):
    audio_bytes = base64.b64decode(base64_audio)
    
    # Save to temp file and load with librosa
    with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as tmp_file:
        tmp_file.write(audio_bytes)
        tmp_path = tmp_file.name
    
    try:
        # Load audio with librosa
        y, sr = librosa.load(tmp_path, sr=16000)
        return y, sr
    finally:
        # Clean up temp file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
