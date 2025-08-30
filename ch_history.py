from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import uuid

app = FastAPI()

# For local testing/CORS with Streamlit UI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For local dev; restrict in prod!
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------ Data Models ------
class Message(BaseModel):
    sender: str  # "user" or "ai"
    content: str

class ChatSession(BaseModel):
    id: str
    messages: List[Message]

# ------ In-memory storage ------
chats: Dict[str, ChatSession] = {}

# ------ API Endpoints ------

@app.post("/new_chat", response_model=ChatSession)
def create_new_chat():
    chat_id = str(uuid.uuid4())
    chat = ChatSession(id=chat_id, messages=[])
    chats[chat_id] = chat
    return chat

@app.post("/send_message/{chat_id}", response_model=ChatSession)
def send_message(chat_id: str, msg: Message):
    if chat_id not in chats:
        raise HTTPException(status_code=404, detail="Chat session not found")
    chats[chat_id].messages.append(msg)
    # Simple echo, replace with your AI call
    if msg.sender == "user":
        ai_reply = Message(sender="ai", content=f"Echo: {msg.content}")
        chats[chat_id].messages.append(ai_reply)
    return chats[chat_id]

@app.get("/chat_history/{chat_id}", response_model=List[Message])
def get_chat_history(chat_id: str):
    if chat_id not in chats:
        raise HTTPException(status_code=404, detail="Chat session not found")
    return chats[chat_id].messages

@app.get("/all_chats", response_model=List[ChatSession])
def get_all_chats():
    return list(chats.values())
