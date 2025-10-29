import streamlit as st
from TTS.api import TTS
import config
import tempfile
import os


@st.cache_resource(show_spinner="Loading speech synthesis model...") 
def get_tts_model():
    """
    Loads the TTS model into memory once.
    """
    try:
        model = TTS(model_name=config.TTS_MODEL, progress_bar=False, gpu=False)
        
        return model
    except Exception as e:
        st.error(f"Failed to load TTS model: {e}")
        st.info(f"Make sure you have downloaded the model files for {config.TTS_MODEL}")
        return None


@st.cache_data(show_spinner="Synthesizing speech...")
def synthesize_speech(text: str) -> bytes | None:
    """
    Synthesizes speech from text and returns audio bytes.
    """
    tts = get_tts_model()
    if tts is None:
        return None
        
    try:
        
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as fp:
            output_path = fp.name
        
        
        tts.tts_to_file(text=text, file_path=output_path)
        
        
        with open(output_path, "rb") as f:
            audio_bytes = f.read()
            
        os.remove(output_path)  
        return audio_bytes

    except Exception as e:
        st.error(f"Error during speech synthesis: {e}")
        return None