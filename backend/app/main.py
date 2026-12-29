import asyncio
from collections import defaultdict
from pathlib import Path
from fastapi import FastAPI, Depends, HTTPException, WebSocket, WebSocketDisconnect, Query, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from .db import Base, engine, get_db, SessionLocal
from .models import User, Conversation, Message
from .schemas import RegisterIn, LoginIn, UserOut, TokenOut, ConversationIn, MessageIn
from .security import hash_password, verify_password, create_token, decode_token

app = FastAPI(title="SPEKY API", version="0.2.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET","POST","OPTIONS"], allow_headers=["Authorization","Content-Type"])

# MVP startup convenience. Production schema changes must use Alembic migrations.
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


@app.get("/", include_in_schema=False)
def web_client():
    """Serve the lightweight, same-origin SPEKY personal web client."""
    return FileResponse(Path(__file__).parent / "static" / "index.html")


def current_user(token: str, db: Session) -> User:
    user_id = decode_token(token)
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(401, "Account not found")
    return user


def bearer_user(authorization: str | None, db: Session) -> User:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(401, "Bearer token required")
    return current_user(authorization[7:].strip(), db)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/auth/register", response_model=TokenOut, status_code=201)
def register(data: RegisterIn, db: Session = Depends(get_db)):
    email = str(data.email).lower()
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(409, "Email is already registered")
    user = User(email=email, display_name=data.display_name.strip(), password_hash=hash_password(data.password))
    if not user.display_name:
        raise HTTPException(422, "Display name is required")
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Email is already registered")
    db.refresh(user)
    return {"access_token": create_token(user.id), "user": user}


@app.post("/auth/login", response_model=TokenOut)
def login(data: LoginIn, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == str(data.email).lower()).first()
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(401, "Incorrect email or password")
    return {"access_token": create_token(user.id), "user": user}


@app.get("/users/me", response_model=UserOut)
def me(authorization: str | None = Header(default=None), db: Session = Depends(get_db)):
    return bearer_user(authorization, db)


@app.get("/users", response_model=list[UserOut])
def search_users(q: str = Query(min_length=2, max_length=80), authorization: str | None = Header(default=None), db: Session = Depends(get_db)):
    user = bearer_user(authorization, db)
    return db.query(User).filter(User.id != user.id, or_(User.email.ilike(f"%{q}%"), User.display_name.ilike(f"%{q}%"))).limit(20).all()


def pair_key(a: int, b: int) -> str:
    return f"{min(a,b)}:{max(a,b)}"


def is_member(conversation: Conversation, user_id: int) -> bool:
    return user_id in (conversation.user1_id, conversation.user2_id)


@app.post("/conversations", status_code=201)
def create_conversation(data: ConversationIn, authorization: str | None = Header(default=None), db: Session = Depends(get_db)):
    me_user = bearer_user(authorization, db)
    other = db.get(User, data.user_id)
    if not other or other.id == me_user.id:
        raise HTTPException(404, "User not found")
    key = pair_key(me_user.id, other.id)
    conversation = db.query(Conversation).filter(Conversation.direct_key == key).first()
    if not conversation:
        conversation = Conversation(direct_key=key, user1_id=min(me_user.id, other.id), user2_id=max(me_user.id, other.id))
        db.add(conversation)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            conversation = db.query(Conversation).filter(Conversation.direct_key == key).first()
        if conversation is None:
            raise HTTPException(409, "Could not create conversation")
    return {"id": conversation.id, "user_id": other.id, "display_name": other.display_name}


@app.get("/conversations")
def list_conversations(authorization: str | None = Header(default=None), db: Session = Depends(get_db)):
    user = bearer_user(authorization, db)
    rows = db.query(Conversation).filter(or_(Conversation.user1_id == user.id, Conversation.user2_id == user.id)).order_by(Conversation.created_at.desc()).all()
    result = []
    for row in rows:
        other_id = row.user2_id if row.user1_id == user.id else row.user1_id
        other = db.get(User, other_id)
        last = db.query(Message).filter(Message.conversation_id == row.id).order_by(Message.id.desc()).first()
        result.append({"id": row.id, "user_id": other_id, "display_name": other.display_name, "last_message": last.body if last else None})
    return result


@app.get("/conversations/{conversation_id}/messages")
def get_messages(conversation_id: int, before_id: int | None = None, limit: int = Query(default=50, ge=1, le=100), authorization: str | None = Header(default=None), db: Session = Depends(get_db)):
    user = bearer_user(authorization, db)
    conversation = db.get(Conversation, conversation_id)
    if not conversation or not is_member(conversation, user.id):
        raise HTTPException(404, "Conversation not found")
    query = db.query(Message).filter(Message.conversation_id == conversation_id)
    if before_id:
        query = query.filter(Message.id < before_id)
    rows = query.order_by(Message.id.desc()).limit(limit).all()
    rows.reverse()
    return [{"id": m.id, "conversation_id": m.conversation_id, "sender_id": m.sender_id, "body": m.body, "created_at": m.created_at.isoformat()} for m in rows]


@app.post("/conversations/{conversation_id}/messages", status_code=201)
def send_message(conversation_id: int, data: MessageIn, authorization: str | None = Header(default=None), db: Session = Depends(get_db)):
    user = bearer_user(authorization, db)
    conversation = db.get(Conversation, conversation_id)
    if not conversation or not is_member(conversation, user.id):
        raise HTTPException(404, "Conversation not found")
    message = Message(conversation_id=conversation_id, sender_id=user.id, body=data.body.strip())
    if not message.body:
        raise HTTPException(422, "Message cannot be empty")
    db.add(message)
    db.commit()
    db.refresh(message)
    payload = {"id": message.id, "conversation_id": conversation_id, "sender_id": user.id, "body": message.body, "created_at": message.created_at.isoformat()}
    try:
        loop = asyncio.get_running_loop()
        loop.create_task(manager.broadcast(conversation_id, payload))
    except RuntimeError:
        pass
    return payload


class ConnectionManager:
    def __init__(self):
        self.connections = defaultdict(set)

    async def connect(self, conversation_id: int, websocket: WebSocket):
        await websocket.accept()
        self.connections[conversation_id].add(websocket)

    def disconnect(self, conversation_id: int, websocket: WebSocket):
        sockets = self.connections.get(conversation_id)
        if sockets is None:
            return
        sockets.discard(websocket)
        if not sockets:
            self.connections.pop(conversation_id, None)

    async def broadcast(self, conversation_id: int, payload: dict):
        dead = []
        for ws in tuple(self.connections.get(conversation_id, ())):
            try:
                await ws.send_json(payload)
            except Exception:
                dead.append(ws)
        for ws in dead:
            self.disconnect(conversation_id, ws)


manager = ConnectionManager()


@app.websocket("/ws/{conversation_id}")
async def websocket_chat(websocket: WebSocket, conversation_id: int, token: str = Query(min_length=1)):
    try:
        user_id = decode_token(token)
    except HTTPException:
        await websocket.close(code=4401)
        return
    db = SessionLocal()
    try:
        conversation = db.get(Conversation, conversation_id)
        if not conversation or not is_member(conversation, user_id):
            await websocket.close(code=4403)
            return
    finally:
        db.close()

    await manager.connect(conversation_id, websocket)
    try:
        while True:
            # Clients send no message payloads over WS; REST is the durable write path.
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(conversation_id, websocket)
