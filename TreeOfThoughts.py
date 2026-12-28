"""Tree-of-thoughts prompting: explore several approaches, judge them, then develop the best one."""
from cep import ask


def tree_of_thoughts(problem: str, branches: int = 3) -> str:
    ideas = ask(
        f"Problem: {problem}\n\nPropose {branches} clearly different approaches. "
        "Number them, one or two sentences each."
    )
    verdict = ask(
        f"Problem: {problem}\n\nCandidate approaches:\n{ideas}\n\n"
        "For each approach, give one strength and one weakness. Then name the best approach and say why."
    )
    plan = ask(
        f"Problem: {problem}\n\nEvaluation of the approaches:\n{verdict}\n\n"
        "Develop the best approach into a short step-by-step plan of no more than six steps."
    )
    return f"Branches:\n{ideas}\n\nEvaluation:\n{verdict}\n\nFinal plan:\n{plan}"


if __name__ == "__main__":
    print(tree_of_thoughts("A small public library wants to double the number of teenagers who visit each month."))
