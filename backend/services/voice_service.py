from llm.ollama_service import ask_llm
from stt.whisper_service import transcribe
from tts.piper_service import text_to_speech

from utils.file_utils import save_uploaded_file


async def process_transcription(file):

    file_path = await save_uploaded_file(file)

    text = transcribe(file_path)

    return {
        "text": text,
    }


async def process_voice(file):

    file_path = await save_uploaded_file(file)

    text = transcribe(file_path)

    reply = ask_llm(text)

    clean_reply = reply.replace("**", "")

    audio_file = text_to_speech(clean_reply)

    return {
        "transcript": text,
        "reply": clean_reply,
        "audio_file": audio_file,
    }