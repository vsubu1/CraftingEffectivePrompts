"""Multi-turn conversation: send the whole history each time so the model remembers earlier turns."""
from cep import chat

if __name__ == "__main__":
    history = []
    for user_turn in [
        "Hi, my name is John David.",
        "I'm visiting Central Park in Manhattan this afternoon.",
        "Ask me one question about why I want to visit, then suggest two things to see there.",
        "What's my name, and where am I going?",
    ]:
        history.append({"role": "user", "content": user_turn})
        reply = chat(history, system="You are a friendly travel assistant. Keep replies under 80 words.")
        history.append({"role": "assistant", "content": reply})
        print(f"User:      {user_turn}\nAssistant: {reply}\n")
