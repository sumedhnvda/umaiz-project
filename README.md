# HCP Log Interaction - AI-First CRM Module

This project implements an AI-powered module for pharma field representatives to log interactions with Healthcare Professionals (HCPs). It features a two-pane layout with a structured form and a conversational chat interface. The chat is powered by a LangGraph agent that can extract structured information, resolve HCPs and materials, log interactions automatically, and suggest follow-up actions based on historical data. 

## Architecture

- **Frontend**: React (Vite) + Redux Toolkit for state management. Uses Inter font and modern CSS variables for styling.
- **Backend**: FastAPI (Python) serving REST endpoints.
- **AI Agent**: LangGraph state graph routing messages and tool calls.
- **LLM**: Groq API providing low-latency inference.
- **Database**: SQLite (local) via SQLAlchemy ORM.

## Setup Instructions

### Prerequisites
- Node.js & npm
- Python 3.11 & `uv` package manager

### Backend Setup
1. Open terminal and navigate to the `backend/` directory:
   ```bash
   cd backend
   ```
2. Create your `.env` file by copying the example:
   ```bash
   cp .env.example .env
   ```
   **Edit `.env` and add your real GROQ_API_KEY.**
3. Install dependencies and start the backend:
   ```bash
   uv sync
   uv run uvicorn app.main:app --reload --port 8000
   ```
   *(Note: The database tables and seed data are initialized automatically on startup via `main.py` using SQLite.)*

### Frontend Setup
1. Open a new terminal and navigate to the `frontend/` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the dev server:
   ```bash
   npm run dev
   ```
   Access the application at `http://localhost:5173`.

## LangGraph Tools

The agent relies on 6 core tools:
1. **`search_hcp`**: Fuzzy-searches the HCPs table to resolve a doctor's name or specialty.
2. **`search_materials`**: Matches free-text mentions to catalog materials or sample SKUs.
3. **`log_interaction`**: Saves the extracted interaction data into the database.
4. **`edit_interaction`**: Modifies an existing logged interaction record based on user corrections.
5. **`summarize_notes`**: Uses a larger context model to parse and summarize long, raw voice transcripts.
6. **`suggest_followups`**: Recommends next-best-actions based on current draft and historical interaction history.

## Models Used

- **`gemma2-9b-it` (Primary)**: Extremely fast response times, perfectly suited for the iterative tool-calling loop.
- **`llama-3.3-70b-versatile` (Context)**: Larger context window and reasoning capabilities, utilized for summarizing long, unstructured text (like voice notes) and as a fallback.

## Known Limitations & Future Improvements
- **Security & Auth**: There is currently no authentication or HCP field-rep scoping. 
- **Voice Input**: Real-time voice-to-text integration for the chat is not fully wired in the UI.
- **Error Handling**: Hard failures in Groq tool calling could use more resilient retry logic inside the LangGraph.
- **Testing**: With more time, comprehensive unit and e2e testing (Playwright/pytest) would be implemented.
