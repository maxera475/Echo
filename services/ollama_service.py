import streamlit as st
import ollama
import config

@st.cache_data(show_spinner="Generating AI response...")
def get_llm_response(prompt: str) -> str | None:
    """
    Generates a response from the Ollama Llama 3 model.
    """
    try:
        client = ollama.Client(host=config.OLLAMA_HOST)
        
    
        response = client.chat(
            model=config.OLLAMA_MODEL,
            messages=[{'role': 'user', 'content': prompt}]
        )
        return response['message']['content']
    
    except Exception as e:
        st.error(f"Error connecting to Ollama: {e}")
        st.info("Please ensure the Ollama server is running and the model is pulled.")
        return None