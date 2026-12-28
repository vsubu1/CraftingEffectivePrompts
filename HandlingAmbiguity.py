"""Handling ambiguity: let the model ask a clarifying question when a request is unclear."""
from cep import ask

SYSTEM = (
    "If the user's question could reasonably mean more than one thing, do not guess. "
    "Reply with one short clarifying question that lists the possible meanings. "
    "If the question is clear, answer it in two sentences."
)

if __name__ == "__main__":
    for q in ["What's the role of a school?", "How long should I bake a 2 kg whole chicken at 180 C?"]:
        print(f"Question: {q}\nReply:    {ask(q, system=SYSTEM)}\n")
    context = "We are talking about schools of fish in the ocean."
    q = "What's the role of a school?"
    print(f"With context '{context}'\nReply:    {ask(context + ' ' + q, system=SYSTEM)}")
