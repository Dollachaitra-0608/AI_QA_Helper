# main.py
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path
from pydantic import BaseModel
from agent import ai_agent
from memory import get_memory

app = FastAPI(title="AI Question-Answer Helper")

# Allow frontend to call API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Request body model
class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(request: ChatRequest):
    user_message = request.message
    reply = ai_agent(user_message)
    return {"response": reply, "memory": get_memory()}

# Path to frontend folder
frontend_path = Path(__file__).parent / "frontend"

# Serve index.html at root
@app.get("/")
def serve_frontend():
    return FileResponse(frontend_path / "index.html")

# Serve static files (CSS, JS)
app.mount("/static", StaticFiles(directory=frontend_path), name="static")
