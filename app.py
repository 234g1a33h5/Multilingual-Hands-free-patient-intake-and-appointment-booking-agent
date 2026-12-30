"""Local demo API. Never enter real patient information."""
from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from agent import workflow
from booking import available
from threading import Lock
import uuid

app = FastAPI(title="Multilingual Intake Demo")
sessions = {}
lock = Lock()

class Turn(BaseModel):
    message: str = Field(min_length=1, max_length=1500)
    session_id: str | None = None

@app.get("/slots")
def slots():
    return available()

@app.post("/chat")
def chat(turn: Turn):
    with lock:
        sid = turn.session_id or uuid.uuid4().hex
        if turn.session_id and sid not in sessions:
            raise HTTPException(404, "Unknown demo session")
        if len(sessions) >= 100 and sid not in sessions:
            raise HTTPException(503, "Restart local demo to clear sessions")
        try:
            state = workflow.invoke({**sessions.get(sid, {}), "message": turn.message})
        except Exception:
            raise HTTPException(503, "Demo temporarily unavailable; check local configuration")
        sessions[sid] = state
    return {"session_id": sid, "response": state["response"], "escalated": state.get("escalated", False)}
