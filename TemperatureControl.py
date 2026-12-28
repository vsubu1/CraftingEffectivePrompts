"""Temperature and effort.

Older models (and OpenAI, Gemini and Ollama today) take a 'temperature' setting:
low values give focused, repeatable answers, high values give more varied ones.
Current Claude models no longer accept temperature; you steer them with 'effort'
(low, medium, high, xhigh, max) and with wording in the prompt. This script shows
both: on Claude it compares effort levels, elsewhere it compares temperatures.
"""
from cep import ask, provider_name

QUESTION = "Explain the difference between happiness and joy in three sentences."

if __name__ == "__main__":
    if provider_name() == "claude":
        for effort in ("low", "high"):
            print(f"--- effort={effort}\n{ask(QUESTION, effort=effort)}\n")
        creative = ask(QUESTION + " Use an unexpected metaphor and a playful tone.")
        print(f"--- prompt asks for creativity\n{creative}")
    else:
        for t in (0.2, 1.2):
            print(f"--- temperature={t}\n{ask(QUESTION, temperature=t)}\n")
