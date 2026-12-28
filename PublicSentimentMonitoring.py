"""Automatic prompt engineering: let the model write a prompt, then use that prompt on real data."""
from cep import ask

POSTS = [
    "Excited to see the new government initiative on climate change!",
    "Disappointed with the budget allocation for healthcare. #HealthcareForAll",
    "Neutral about the recent policy changes. Waiting to see the impact.",
    "Feeling positive about the economic recovery. #EconomyGrowth",
]


def generate_prompt() -> str:
    return ask(
        "Write a prompt that tells a language model to classify the sentiment of one social media post "
        "about public policy as Positive, Negative or Neutral and to give a reason of at most ten words. "
        "The output format must be 'Sentiment: <label> | Reason: <reason>'. "
        "Use {post} as the placeholder for the post. Reply with the prompt only."
    )


if __name__ == "__main__":
    template = generate_prompt()
    print("Prompt written by the model:\n" + template + "\n")
    for i, post in enumerate(POSTS, 1):
        print(f"{i}. {post}\n   {ask(template.replace('{post}', post))}")
