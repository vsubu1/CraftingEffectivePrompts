"""Constraint handling: state rules the answer must follow, then check them."""
from cep import ask

TEMPLATE = "Given the following constraints:\n{constraints}\n\nExplain the concept of {question}."
CONSTRAINTS = "- Use exactly 3 sentences.\n- Do not use the words 'heat' or 'temperature'.\n- Use one everyday example."

if __name__ == "__main__":
    answer = ask(TEMPLATE.format(constraints=CONSTRAINTS, question="the greenhouse effect"))
    print(answer)
    banned = [w for w in ("heat", "temperature") if w in answer.lower()]
    print("\nCheck - banned words used:", banned or "none")
