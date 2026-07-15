import os
import subprocess


def text_to_speech(text: str):

    os.makedirs("outputs", exist_ok=True)

    output_file = "outputs/reply.wav"

    command = [
        "piper",
        "-m", "voices/en_US-lessac-medium.onnx",
        "-c", "voices/en_US-lessac-medium.onnx.json",
        "-f", output_file
    ]

    subprocess.run(
        command,
        input=text,
        text=True,
        check=True
    )

    return "reply.wav"