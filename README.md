# AI Chat Agent

A fully offline AI-powered customer support chat agent built with Python, FastAPI, LLaMA.cpp, and Gradio.

## Features

- 100% offline — runs locally on your GPU or CPU
- Powered by **Qwen2.5-3B-Instruct (GGUF)** via `llama-cpp-python`
- REST API backend built with **FastAPI**
- Chat UI built with **Gradio**
- Persistent chat history stored in **SQLite** via SQLAlchemy
- Multi-session support with auto-titled conversations
- Token usage and response time tracking per message

## Project Structure

```
ai_chat_agent/
├── main.py          # FastAPI backend (REST API)
├── llm_engine.py    # LLaMA.cpp model loader + inference
├── database.py      # SQLAlchemy models + SQLite setup
├── ui.py            # Gradio frontend
├── models/          # Place your .gguf model file here
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10+
- A CUDA-capable GPU (recommended) or CPU
- ~2.5 GB disk space for the model

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai_chat_agent.git
cd ai_chat_agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the model

Download the model from Hugging Face and place it in the `models/` folder:

```
models/qwen2.5-3b-instruct-q4_k_m.gguf
```

Model link: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF

### 5. Run the backend

```bash
uvicorn main:app --reload
```

API will be available at: `http://localhost:8000`  
Swagger docs: `http://localhost:8000/docs`

### 6. Run the UI (in a separate terminal)

```bash
python ui.py
```

Chat UI will be available at: `http://localhost:7860`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/chat` | Send a message, get a reply |
| GET | `/sessions` | List all chat sessions |
| GET | `/sessions/{id}/messages` | Get messages for a session |
| DELETE | `/sessions/{id}` | Delete a session |

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/)
- [llama-cpp-python](https://github.com/abetlen/llama-cpp-python)
- [Gradio](https://www.gradio.app/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Qwen2.5](https://huggingface.co/Qwen)

## License

MIT License
