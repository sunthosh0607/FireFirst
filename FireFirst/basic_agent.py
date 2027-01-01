import ollama

MODEL = "qwen2.5:1.5b"

SYSTEM_PROMPT = """
You are FireFirst Assistant, a helpful AI agent.
Answer the user's questions clearly and simply.
Use beginner-friendly examples when explaining AI.
If you are unsure, say so. Do not invent facts.
"""

print("🔥 FireFirst AI Agent")
print("Type 'exit' to stop.\n")

messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("FireFirst: Goodbye!")
        break

    if not user_input:
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = ollama.chat(
            model=MODEL,
            messages=messages,
            options={"num_predict": 200}
        )

        answer = response.message.content
        print("\nFireFirst:", answer, "\n")

        messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        print("Error:", e)
        messages.pop()