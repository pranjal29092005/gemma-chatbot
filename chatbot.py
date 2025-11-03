import streamlit as st
import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Ollama API configuration from environment variables
OLLAMA_API_URL = os.getenv("OLLAMA_API_URL", "http://localhost:11434/api/chat")
MODEL_NAME = os.getenv("MODEL_NAME", "gemma3:1b")
API_KEY = os.getenv("API_KEY", "")

# Set page config
st.set_page_config(page_title="Gemma Chatbot", page_icon="🤖", layout="wide")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display title
st.title("🤖 Gemma Chatbot")
st.caption("A simple chatbot powered by Ollama Gemma 2")

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What would you like to know?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Display assistant response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            # Prepare the request payload
            payload = {
                "model": MODEL_NAME,
                "messages": st.session_state.messages,
                "stream": True
            }
            
            # Make streaming request to Ollama
            response = requests.post(OLLAMA_API_URL, json=payload, stream=True)
            response.raise_for_status()
            
            # Stream the response
            for line in response.iter_lines():
                if line:
                    try:
                        chunk = json.loads(line.decode('utf-8'))
                        if 'message' in chunk and 'content' in chunk['message']:
                            content = chunk['message']['content']
                            full_response += content
                            message_placeholder.markdown(full_response + "▌")
                    except json.JSONDecodeError:
                        continue
            
            message_placeholder.markdown(full_response)
            
        except requests.exceptions.ConnectionError:
            full_response = "❌ Error: Cannot connect to Ollama. Please make sure Ollama is running (run 'ollama serve' in terminal)."
            message_placeholder.markdown(full_response)
        except Exception as e:
            full_response = f"❌ Error: {str(e)}"
            message_placeholder.markdown(full_response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})

# Add a button to clear chat history
if st.sidebar.button("Clear Chat History"):
    st.session_state.messages = []
    st.rerun()

# Display chat statistics in sidebar
st.sidebar.title("Chat Statistics")
st.sidebar.write(f"Total messages: {len(st.session_state.messages)}")

# Display Ollama info in sidebar
st.sidebar.title("Model Info")
st.sidebar.write(f"Model: {MODEL_NAME}")
st.sidebar.write("API: Ollama Local")
