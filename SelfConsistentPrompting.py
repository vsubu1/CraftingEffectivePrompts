"""Self-consistency prompting: ask the same question several times and keep the majority answer."""
from collections import Counter

from cep import ask

QUESTION = (
    "When I was 6, my sister was half my age. Now I am 70. How old is my sister? "
    "Think it through, then end with a line 'Answer: <number>'."
)


def final_answer(reply: str) -> str:
    for line in reversed(reply.splitlines()):
        if line.lower().startswith("answer:"):
            return line.split(":", 1)[1].strip()
    return reply.strip().splitlines()[-1]


def self_consistent_prompt(question: str, runs: int = 5) -> tuple[str, list[str]]:
    answers = [final_answer(ask(question, effort="low")) for _ in range(runs)]
    winner, _ = Counter(answers).most_common(1)[0]
    return winner, answers


if __name__ == "__main__":
    winner, answers = self_consistent_prompt(QUESTION)
    print("Answers from each run:", answers)
    print("Most consistent answer:", winner)
