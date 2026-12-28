"""Generated-knowledge prompting: first ask for relevant facts, then answer using those facts."""
from cep import ask


def generated_knowledge_prompt(question: str) -> tuple[str, str]:
    facts = ask(f"List five short, accurate facts that help answer this question: {question}")
    answer = ask(
        f"Facts:\n{facts}\n\nUsing only the facts above, answer the question in two or three sentences.\n"
        f"Question: {question}"
    )
    return facts, answer


if __name__ == "__main__":
    question = "Why do astronauts on the International Space Station float?"
    facts, answer = generated_knowledge_prompt(question)
    print("Step 1, generated knowledge:\n" + facts)
    print("\nStep 2, answer:\n" + answer)
