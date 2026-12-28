"""Document review: extract parties, legal entities and key terms from a contract clause."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

from cep import ask_json

SCHEMA = {
    "type": "object",
    "properties": {
        "parties": {"type": "array", "items": {"type": "string"}},
        "legal_entities": {"type": "array", "items": {"type": "string"}},
        "key_terms": {"type": "array", "items": {"type": "string"}},
        "dates_and_amounts": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["parties", "legal_entities", "key_terms", "dates_and_amounts"],
    "additionalProperties": False,
}

SAMPLE = (
    "This Services Agreement is made on 1 March 2027 between Acme Analytics LLC, a Delaware limited liability "
    "company (the 'Provider'), and Blue River Foods Inc. (the 'Client'). The Provider will deliver monthly sales "
    "dashboards for a fee of USD 4,500 per month. Either party may terminate with 30 days' written notice. "
    "This Agreement is governed by the laws of the State of New York."
)

if __name__ == "__main__":
    import json

    text = sys.argv[1] if len(sys.argv) > 1 else SAMPLE
    result = ask_json(f"Extract the parties, legal entities, key terms, and dates and amounts from:\n\n{text}", SCHEMA)
    print(json.dumps(result, indent=2))
