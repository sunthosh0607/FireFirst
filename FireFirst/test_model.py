from ollama import chat

print("FireFirst is starting...", flush=True)
print("Connecting to Qwen AI...", flush=True)

try:
    response = chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": "Explain AI agents in 3 simple points."
            }
        ]
    )

    print("\nQwen Response:")
    print(response.message.content)

except Exception as e:
    print("\nError:", e)