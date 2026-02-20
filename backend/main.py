from fastapi import FastAPI
from pydantic import BaseModel
from utils import get_ai_response
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend localhost for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, set to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
@app.get("/")
def read_root():
    return {"message": "Chat API is running!"}
@app.post("/api/chat")
def chat(req: ChatRequest):
    try:
        ai_reply = get_ai_response(req.message)
        return {"reply": ai_reply}
    except Exception as e:
        return {"error": str(e)}