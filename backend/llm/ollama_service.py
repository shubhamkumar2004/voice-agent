from ollama import chat


def ask_llm(prompt: str) -> str:

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a voice assistant. "
                    "Respond in plain text only. "
                    "Never use Markdown, bullet points, bold text, "
                    "italics, emojis, or any special formatting. "
                    "Keep responses natural and suitable for being spoken aloud."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    return response.message.content