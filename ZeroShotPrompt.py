"""Zero-shot prompting: ask for a task with no examples at all."""
from cep import ask


def zero_shot_prompt(task: str) -> str:
    prompt = f"{task}\nAnswer in one short sentence."
    return ask(prompt)


if __name__ == "__main__":
    task = "Complete the sentence: A triangle has three _____"
    print("Prompt:", task)
    print("Answer:", zero_shot_prompt(task))
