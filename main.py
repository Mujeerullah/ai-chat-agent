# main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db, ChatSession, Message
from llm_engine import generate_response
import uuid

app = FastAPI(title="AI Chat Agent")


# ── Request/response models ──────────────────────────────────────
class ChatRequest(BaseModel):
    session_id: str | None = None   # None = start new session
    message: str


class ChatResponse(BaseModel):
    session_id: str
    reply: str
    tokens_used: int
    response_time_ms: float


# ── Endpoints ────────────────────────────────────────────────────

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, db: Session = Depends(get_db)):
    # Create or fetch session
    if req.session_id:
        session = db.query(ChatSession).filter_by(id=req.session_id).first()
        if not session:
            raise HTTPException(404, "Session not found")
    else:
        session = ChatSession(id=str(uuid.uuid4()))
        # Use first 40 chars of first message as title
        session.title = req.message[:40] + ("..." if len(req.message) > 40 else "")
        db.add(session)
        db.commit()

    # Load conversation history from DB
    past = db.query(Message).filter_by(session_id=session.id).order_by(Message.id).all()
    history = [{"role": m.role, "content": m.content} for m in past]

    # Generate response from LLM
    result = generate_response(history, req.message)

    # Auto-save both messages to DB
    db.add(Message(
        session_id=session.id,
        role="user",
        content=req.message
    ))
    db.add(Message(
        session_id=session.id,
        role="assistant",
        content=result["text"],
        tokens_used=result["tokens"],
        response_time_ms=result["ms"]
    ))
    db.commit()

    return ChatResponse(
        session_id=session.id,
        reply=result["text"],
        tokens_used=result["tokens"],
        response_time_ms=result["ms"]
    )


@app.get("/sessions")
def list_sessions(db: Session = Depends(get_db)):
    sessions = db.query(ChatSession).order_by(ChatSession.created_at.desc()).all()
    return [{"id": s.id, "title": s.title, "created_at": str(s.created_at)} for s in sessions]


@app.get("/sessions/{session_id}/messages")
def get_messages(session_id: str, db: Session = Depends(get_db)):
    msgs = db.query(Message).filter_by(session_id=session_id).order_by(Message.id).all()
    return [{"role": m.role, "content": m.content, "timestamp": str(m.timestamp)} for m in msgs]


@app.delete("/sessions/{session_id}")
def delete_session(session_id: str, db: Session = Depends(get_db)):
    db.query(Message).filter_by(session_id=session_id).delete()
    db.query(ChatSession).filter_by(id=session_id).delete()
    db.commit()
    return {"deleted": session_id}