# Gemma Chatbot with Streamlit

A simple chatbot application using Streamlit and Ollama's Gemma 3 model.

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd "jemma 3"
```

2. Install the required packages:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
   - Copy `.env.example` to `.env`:
     ```bash
     copy .env.example .env
     ```
   - Edit `.env` and add your configuration:
     ```
     OLLAMA_API_URL=http://localhost:11434/api/chat
     MODEL_NAME=gemma3:1b
     API_KEY=your_actual_api_key_here
     ```

## Usage

1. Make sure Ollama is running:
```bash
ollama serve
```

2. Run the application:
```bash
streamlit run chatbot.py
```

The app will open in your default web browser at `http://localhost:8501`

## Features

- 💬 Chat interface similar to ChatGPT
- 🔄 Streaming responses for a better user experience
- 📊 Chat history maintained during the session
- 🗑️ Clear chat history button
- 📈 Chat statistics in the sidebar
- 🔒 Secure API key management using environment variables

## Security

- The `.env` file containing your API key is automatically excluded from Git via `.gitignore`
- Never commit your `.env` file to version control
- Use `.env.example` as a template for other developers
