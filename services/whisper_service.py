import streamlit as st
import whisper
import config
import tempfile
import os


import librosa
import io
import numpy as np

@st.cache_resource(show_spinner="Loading speech-to-text model...")
def get_whisper_model():
    """
    Loads the local Whisper model into memory once.
    """
    try:
        model = whisper.load_model(config.LOCAL_WHISPER_MODEL)
        return model
    except Exception as e:
        st.error(f"Failed to load local Whisper model: {e}")
        st.info("Make sure you have 'openai-whisper' installed. You may also need to install 'ffmpeg' on your system.")
        return None

@st.cache_data(show_spinner="Transcribing audio...")
def transcribe_audio(audio_bytes: bytes) -> str | None:
    """
    Transcribes audio bytes using the local Whisper model.
    
    --- THIS VERSION IS MODIFIED ---
    It uses librosa to load audio bytes directly into a NumPy array,
    bypassing whisper's internal file loader, which requires ffmpeg.
    """
    model = get_whisper_model()
    if model is None:
        return None
    
    try:
       
        audio_stream = io.BytesIO(audio_bytes)
        
        
        audio_array, sample_rate = librosa.load(audio_stream, sr=16000, mono=True)
        
        
        audio_array_float32 = audio_array.astype(np.float32)

        
        transcription = model.transcribe(audio_array_float32, fp16=False)
        
        return transcription['text']
        
    except Exception as e:
        st.error(f"Error during local transcription: {e}")
        if "soundfile" in str(e):
             st.warning("Audio loading via librosa failed. You may need to install 'soundfile': pip install soundfile")
        return None