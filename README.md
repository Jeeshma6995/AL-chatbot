# AI Chatbot

A simple AI chatbot built with Python, FastAPI, and Google's Gemini model using LangChain. The chatbot accepts user messages, generates responses using an LLM, and stores conversation history in a JSON file.

## Tech Stack

- **Python** – Core programming language
- **FastAPI** – Backend API framework
- **Uvicorn** – ASGI server for running the application
- **LangChain** – Integration with the language model
- **Google Gemini** – AI model (`gemini-3.5-flash-lite`)
- **JSON** – Local storage for conversation history

## Project Structure

```text
AI-Chatbot/
│
├── main.py       # FastAPI application and request handling
├── llm.py        # LLM setup and response generation
└── data.json     # Conversation history (local storage)
```

## Features

- Accepts user messages through a backend API.
- Generates AI responses using Google's Gemini model.
- Uses LangChain to interact with the language model.
- Stores user messages and chatbot responses in JSON format.
- Runs locally using Uvicorn.

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Jeeshma6995/AL-chatbot.git
```

Navigate into the project folder:

```bash
cd AL-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn langchain langchain-google-genai
```

### 4. Configure API key

The application requires a Google Gemini API key.

Enter your API key in the terminal when prompted by the application. Do not share or commit your API key to GitHub.

## Running the Application

Start the FastAPI server using Uvicorn:

```bash
cd "ai chatbot"
uvicorn main:app --reload
```

The server will run locally at:

http://127.0.0.1:8000

### API Documentation

FastAPI provides interactive API documentation at:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

Use the documentation to view the available endpoints and send requests to the chatbot.

## Conversation Storage

Conversation history is stored locally in `data.json` in JSON format.

The file stores user messages and corresponding chatbot responses. The conversation history is maintained on the machine where the application is running.

## Notes

- A valid Gemini API key is required.
- The application runs locally and is not deployed publicly.
- Conversation data is stored locally.
- Each user running the project will have their own local conversation history.

## Future Improvements

- Build a frontend for the chatbot.
- Add PDF-based question answering using RAG.
- Improve conversation management and memory.
- Deploy the application online.

---

Built as a learning project to explore backend development, API communication, and integration of Large Language Models (LLMs).
