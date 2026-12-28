"""Translation: a reusable prompt template with the sentence and target language filled in."""
import sys

from cep import ask

TEMPLATE = (
    "Translate the sentence below from English to {language}. "
    "Keep the meaning and tone. Reply with the translation only.\n\nSentence: {sentence}"
)


def translate(sentence: str, language: str) -> str:
    return ask(TEMPLATE.format(sentence=sentence, language=language))


if __name__ == "__main__":
    sentence = sys.argv[1] if len(sys.argv) > 1 else "Learning a new language opens doors to new friendships."
    for language in ["French", "German", "Japanese", "Spanish", "Hindi"]:
        print(f"{language:9} {translate(sentence, language)}")
