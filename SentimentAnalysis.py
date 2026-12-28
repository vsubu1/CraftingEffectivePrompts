"""Sentiment analysis with a structured (JSON) answer."""
from cep import ask_json

SCHEMA = {
    "type": "object",
    "properties": {
        "sentiment": {"type": "string", "enum": ["positive", "negative", "neutral", "mixed"]},
        "confidence": {"type": "number"},
        "reason": {"type": "string"},
    },
    "required": ["sentiment", "confidence", "reason"],
    "additionalProperties": False,
}

if __name__ == "__main__":
    for text in [
        "The food was amazing but the service was painfully slow.",
        "Best purchase I've made all year!",
        "The train leaves at 9:15 from platform 4.",
    ]:
        print(text, "\n ->", ask_json(f"Analyse the sentiment of this text. Confidence is 0 to 1.\n\n{text}", SCHEMA))
