# Nexora AI

An early-stage hybrid AI assistant prototype built with Python and Streamlit.

## Features
- Offline inference using Ollama (download a model first).
- Online inference using OpenRouter.
- Local-first automatic mode with explicit consent for cloud fallback.
- Session-based chat history and clear-chat control.

## Windows setup
Install Python and Ollama, then run:
```powershell
git clone https://github.com/shivanshbobariya80-create/nexora-ai.git
cd nexora-ai
python -m pip install -r requirements.txt
ollama pull llama3.2
python -m streamlit run app.py
```
Keep Ollama running. For online mode, enter your own OpenRouter API key in the sidebar and select an available model. Cloud usage may incur charges. Never commit credentials.

## Tests
```
python -m unittest discover -s tests
```
Tests mock network requests. Live model integration has not yet been verified.

## Roadmap
Persistent local history, streaming responses, accessibility improvements and optional productivity integrations.
