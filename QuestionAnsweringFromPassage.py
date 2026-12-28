"""Answering questions from a passage, with a fallback answer when the passage has none."""
from cep import ask

PASSAGE = """1. Speech-to-Text Conversion: The first step in voice recognition is converting spoken words into text, using acoustic and language models.
2. Natural Language Understanding (NLU): Once the words are text, NLP techniques work out the meaning and intent behind them, including entities, sentiment and context.
3. Intent Recognition: The assistant identifies what the user wants, such as setting a reminder or playing music.
4. Response Generation: The assistant creates a suitable reply, which may involve looking up information or running a command.
5. Voice Synthesis (Text-to-Speech): When the assistant replies aloud, text-to-speech technology turns the text into natural-sounding speech."""

SYSTEM = "You answer questions only from the given passage."

if __name__ == "__main__":
    for q in ["Explain NLU.", "Which company invented the first voice assistant?"]:
        prompt = (f'Use the passage to answer the question. If the answer is not in the passage, write '
                  f'"No specific topic found."\n\nPassage:\n"""\n{PASSAGE}\n"""\n\nQuestion: {q}')
        print(f"Q: {q}\nA: {ask(prompt, system=SYSTEM)}\n")
