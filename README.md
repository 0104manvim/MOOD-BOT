# 🎭 Mood Bot — Generative AI Chatbot

🚀 **Live Demo:** [Try Mood Bot](https://mood-bot-xapksbuzzrasbpmugl3hrh.streamlit.app/)

💻 **Source Code:** [GitHub Repository](https://github.com/0104manvim/MOOD-BOT)

A mood-based AI chatbot built using Streamlit, LangChain and NVIDIA Nemotron.

## Features
- 😂 Funny Mode — Humorous and entertaining responses.
- 😘 Flirty Mode — Playful and charming conversations.
- 😡 Angry Mode — Bold and angry-style responses.
- Interactive chat interface built with Streamlit.
- Conversation history maintained during the session.
- Switch between different chatbot personalities.

## Tech Stack
- Python
- Streamlit
- LangChain
- NVIDIA Nemotron
- NVIDIA AI Endpoints API

## Run Locally

```bash
uv pip install -r chatmodels/requirements.txt
streamlit run chatmodels/UI_chatBot.py
```

## API Configuration

Create a `.env` file in the project root:

```env
NVIDIA_API_KEY=your_api_key
```

Never share your API key publicly.

## Deployment

Deployed using Streamlit Community Cloud.

## Author

Manvi Maheshwari