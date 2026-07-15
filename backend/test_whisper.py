from stt.whisper_service import transcribe

result = transcribe("samples/speech.wav")

print(result)