"""Story generator used by the Hugging Face Spaces app."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

from cep import ask


def get_response(story_style: str, age_group: str) -> str:
    return ask(
        f"Write a {story_style.lower()} story with a clear moral for {age_group.lower()}. "
        "Keep it under 300 words, give it a title, and end with 'Moral: ...'."
    )


if __name__ == "__main__":
    print(get_response("Mystery", "Teenagers"))
