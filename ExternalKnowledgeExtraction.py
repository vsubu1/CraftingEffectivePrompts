"""Incorporating external knowledge: fetch a web page and answer only from its text."""
import re
import sys
import urllib.request

from cep import ask

URL = "https://en.wikipedia.org/wiki/Arkansas"


def page_text(url: str, limit: int = 60000) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "crafting-effective-prompts-example"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    html = re.sub(r"(?s)<(script|style).*?</\1>", " ", html)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))[:limit]


def answer_from(url: str, question: str) -> str:
    prompt = (
        f"<document>\n{page_text(url)}\n</document>\n\n"
        f"Using only the document, answer: {question}\n"
        "If the document does not contain the answer, reply 'not found'."
    )
    return ask(prompt)


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "Who was the first European to reach Arkansas?"
    print("Question:", question)
    print("Answer:  ", answer_from(URL, question))
