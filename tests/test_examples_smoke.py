"""Smoke test: run every example end to end with a stand-in model, so code errors show up
without an API key. The stand-in's text is never used as book output; real outputs come
from run_all.py with a real provider."""
import json
import runpy
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import cep.llm as llm  # noqa: E402

SCRIPTS = sorted(p.name for p in ROOT.glob("*.py") if p.name != "run_all.py")
FOLDER_SCRIPTS = [
    "SummarizeTexts/utils.py", "SummarizeTexts/DocumentReview.py", "TellMeAStory/utils.py",
    "MultimodelPrompting/utils.py", "ClinicalDocumentAnalysis/utils.py", "QAUsingChromaDB/utils.py",
    "NewChapters/EvaluatingPrompts.py",
]


def fake_value(schema):
    t = schema.get("type")
    if t == "object":
        return {k: fake_value(v) for k, v in schema["properties"].items()}
    if t == "array":
        return [fake_value(schema["items"])]
    if "enum" in schema:
        return schema["enum"][0]
    return 0.5 if t == "number" else "stub"


@pytest.fixture(autouse=True)
def stand_in_model(monkeypatch):
    calls = []

    def fake(messages, system, max_tokens, temperature, effort, schema):
        calls.append(messages)
        assert messages and messages[-1]["role"] == "user"
        return json.dumps(fake_value(schema)) if schema else "stub reply {post}\nAnswer: 3"

    monkeypatch.setenv("LLM_PROVIDER", "stub")
    monkeypatch.setitem(llm._PROVIDERS, "stub", fake)
    monkeypatch.setattr(sys, "argv", ["x"])
    return calls


@pytest.mark.parametrize("script", SCRIPTS + FOLDER_SCRIPTS)
def test_example_runs(script, stand_in_model, monkeypatch, tmp_path):
    if script == "ExternalKnowledgeExtraction.py":
        import ExternalKnowledgeExtraction as ek  # noqa: F401
        monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: type("R", (), {"read": lambda s: b"<p>De Soto</p>"})())
    path = ROOT / script
    monkeypatch.chdir(tmp_path)  # anything a script writes lands in a temp folder
    runpy.run_path(str(path), run_name="__main__")
    assert stand_in_model, "the example never called the model"
