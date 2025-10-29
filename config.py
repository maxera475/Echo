import os
from dotenv import load_dotenv


load_dotenv()


LOCAL_WHISPER_MODEL = "base" 


OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = "llama3"

TTS_MODEL = "tts_models/en/ljspeech/tacotron2-DDC"