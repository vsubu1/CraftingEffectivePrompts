"""Contextual prompts: the same request gives very different results when the context changes."""
from cep import ask

REQUEST = "Explain what a firewall is in at most three sentences."

if __name__ == "__main__":
    for context in [
        "You are talking to a ten-year-old who loves castles.",
        "You are briefing a network engineer preparing for a security audit.",
        "You are a fire-safety officer speaking to builders.",
    ]:
        print(f"--- context: {context}\n{ask(REQUEST, system=context)}\n")
