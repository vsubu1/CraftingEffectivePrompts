"""Clinical document analysis: read PDFs and extract fields into a table with a JSON schema."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets this folder import the shared cep helper

import pandas as pd
from pypdf import PdfReader

from cep import ask_json

FIELDS = ["Patient name", "Medical Conditions", "Medications", "Procedures", "Dates", "Diagnosis", "Fees"]
SCHEMA = {
    "type": "object",
    "properties": {f: {"type": "string"} for f in FIELDS},
    "required": FIELDS,
    "additionalProperties": False,
}


def get_pdf_text(pdf) -> str:
    return "\n".join(page.extract_text() or "" for page in PdfReader(pdf).pages)


def extract_data_from_pdf(text: str) -> dict:
    prompt = (
        "Extract these fields from the clinical record below. Join several values with '; '. "
        "Write 'Not stated' when a field is missing. Do not guess.\n\n"
        f"<record>\n{text}\n</record>"
    )
    return ask_json(prompt, SCHEMA)


def create_docs(pdf_files) -> pd.DataFrame:
    rows = [extract_data_from_pdf(get_pdf_text(f)) for f in pdf_files]
    return pd.DataFrame(rows, columns=FIELDS)


if __name__ == "__main__":
    here = Path(__file__).parent
    files = [Path(f) for f in sys.argv[1:]] or sorted(here.glob("*.pdf"))
    df = create_docs(files)
    out = Path.cwd() / "clinical_extract.csv"
    df.to_csv(out, index=False)
    print(df.to_string(index=False))
    print(f"\nSaved {out.name}")
