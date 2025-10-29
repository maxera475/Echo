import streamlit as st
import io

from audio_recorder_streamlit import audio_recorder

from services.whisper_service import transcribe_audio
from services.ollama_service import get_llm_response
from services.tts_service import synthesize_speech


st.set_page_config(
    page_title="S2S AI Assistant",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded"
)


if 'transcript' not in st.session_state:
    st.session_state.transcript = None
if 'llm_response' not in st.session_state:
    st.session_state.llm_response = None
if 'response_audio' not in st.session_state:
    st.session_state.response_audio = None
if 'last_processed_audio' not in st.session_state:
    st.session_state.last_processed_audio = None


with st.sidebar:
    st.title("🎙️ S2S AI Assistant")
    st.markdown("""
    This is an industry-level demo of a Speech-to-Speech (S2S) AI assistant.
    
    **Stack:**
    - **UI:** Streamlit
    - **STT:** Local Whisper
    - **LLM:** Ollama (Llama 3)
    - **TTS:** Coqui/Mozilla TTS
    
    **Instructions:**
    1.  Click the microphone icon to record.
    2.  Click the icon again to stop.
    3.  The app will process the audio.
    """)
    st.markdown("---")
    st.info("Ensure your Ollama server is running.")


st.title("Speak, Listen, Interact")

col_input, col_output = st.columns(2, gap="large")

with col_input:
    st.header("Your Input")
    

    audio_bytes = audio_recorder(
        text="Click to record:",
        recording_color="#e84040",
        neutral_color="#6aa36f",
        icon_name="microphone",
        icon_size="2x",
        pause_threshold=300.0,  
    )

   
    if audio_bytes is not None and audio_bytes != st.session_state.get('last_processed_audio'):
        # Save the audio bytes to prevent reprocessing
        st.session_state.last_processed_audio = audio_bytes
        
        # Display the recorded audio
        st.audio(audio_bytes, format='audio/wav')
        
        
        transcript_text = transcribe_audio(audio_bytes) 
    
    
        
        if transcript_text:
            st.session_state.transcript = transcript_text
            
            
            llm_response_text = get_llm_response(transcript_text)
            
            if llm_response_text:
                st.session_state.llm_response = llm_response_text
                
                
                response_audio_bytes = synthesize_speech(llm_response_text)
                st.session_state.response_audio = response_audio_bytes
            else:
                st.session_state.llm_response = None
                st.session_state.response_audio = None
        else:
            st.session_state.transcript = None
            st.session_state.llm_response = None
            st.session_state.response_audio = None


with col_output:
    st.header("AI Output")

    if st.session_state.transcript:
        with st.expander("Show Your Transcribed Text", expanded=False):
            st.write(st.session_state.transcript)
    
    if st.session_state.llm_response:
        st.markdown("### AI Response Text:")
        st.write(st.session_state.llm_response)
        
        if st.session_state.response_audio:
            st.markdown("### AI Response Audio:")
            st.audio(st.session_state.response_audio, format='audio/wav')
        else:
            st.error("Failed to generate audio for the response.")
            
    elif st.session_state.transcript:
        st.error("Failed to get an AI response.")
        
    else:
        st.info("The AI's response will appear here once you've spoken.")