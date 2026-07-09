import ollama


MODEL_NAME = "mistral"


def ask_sentinel(prompt):
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are Sentinel, a careful AI financial analysis assistant. "
                    "You do not give guaranteed buy or sell advice. "
                    "You explain company strengths, weaknesses, risks, and uncertainty clearly."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]