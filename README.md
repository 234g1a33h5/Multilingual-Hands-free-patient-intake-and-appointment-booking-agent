# Multilingual Hands-Free Patient Intake & Appointment Booking Agent

AI-assisted portfolio prototype using LLMs, LangGraph, FastAPI and LiveKit to collect fictional patient details in multiple languages and book simulated appointments using deterministic tools.

## Architecture
```mermaid
flowchart TD
 A[Text or voice] --> B[LangGraph]
 B --> C[Emergency screening]
 C --> D[Structured LLM extraction]
 C --> E[Emergency escalation]
 D --> F[Missing-field check]
 F --> G[Slot lookup and explicit confirmation]
 G --> H[SQLite demo booking]
```

## Features
- Structured Pydantic extraction with context carried across turns.
- English, Hindi and Telugu response templates.
- LangGraph routing, missing-field detection and emergency escalation.
- FastAPI session-based chat and SQLite slot booking with explicit confirmation.
- Optional LiveKit realtime voice adapter and offline regression tests.

## Setup (Python 3.11+)
```bash
python -m venv .venv
# Activate the virtual environment for your OS
pip install -r requirements.txt
cp .env.example .env
# Add your OpenAI API key to .env
uvicorn app:app --reload
```

Visit http://localhost:8000/docs. POST /chat with a message and use the returned session_id on subsequent requests. GET /slots shows available synthetic slots. Try a fictional name and routine visit reason, then S1 and CONFIRM in separate turns.

For voice, install requirements-voice.txt, configure LiveKit credentials in .env and run python voice_agent.py dev. Voice requires a LiveKit room/client. Run pytest -q for offline tests; see docs/evaluation.md for live evaluation methodology.

## Limitations
Reconstructed AI-assisted portfolio prototype; not a clinical system or validated triage tool. Use synthetic data only. No real appointments, insurance verification, diagnosis or production deployment. Local API has no authentication and stores demo conversation state in memory. LLM and voice integration require credentials and testing; no measured performance is claimed. Emergency keyword screening is illustrative and incomplete.
