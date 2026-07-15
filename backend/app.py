from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
import os

from llm.ollama_service import ask_llm
from services.voice_service import process_voice, process_transcription

app = FastAPI()

os.makedirs("outputs", exist_ok=True)

app.mount(
    "/outputs",
    StaticFiles(directory="outputs"),
    name="outputs"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Voice Agent API is running 🚀"
    }


@app.post("/chat")
def chat_with_ai(request: ChatRequest):

    reply = ask_llm(request.message)

    return {
        "reply": reply
    }


@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    return await process_transcription(file)


@app.post("/voice-chat")
async def voice_chat(file: UploadFile = File(...)):
    return await process_voice(file)


@app.post("/voice-chat/audio")
async def voice_chat_audio(file: UploadFile = File(...)):

    voice_response = await process_voice(file)

    return FileResponse(
    path=voice_response["audio_file"],
    media_type="audio/wav",
    filename="reply.wav"
    )