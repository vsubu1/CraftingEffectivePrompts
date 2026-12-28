"""Multimodal prompting: send an image together with a text question."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

from cep import ask_about_image

PROMPT = "Describe this image in three sentences, then list any text or numbers you can read in it."


def query_agent(image_path, question: str = PROMPT) -> str:
    return ask_about_image(image_path, question)


if __name__ == "__main__":
    image = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("sample_chart.png")
    print(query_agent(image))
