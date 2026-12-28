"""Text generation: a story whose style and audience come from template variables."""
from cep import ask

TEMPLATE = (
    "Write a {style} story with a clear moral for {audience}. "
    "Keep it under 250 words, give it a title, and end with the line 'Moral: ...'."
)


def generate_story(style: str, audience: str) -> str:
    return ask(TEMPLATE.format(style=style, audience=audience))


if __name__ == "__main__":
    print(generate_story("adventure", "children aged 6 to 9"))
