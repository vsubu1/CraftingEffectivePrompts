"""Run every example with the real provider and save what it prints to outputs/<provider>/.

    python run_all.py                 # all examples
    python run_all.py FewShotPrompts  # only names that contain this text

These saved files are the outputs printed in the book.
"""
import datetime
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXAMPLES = sorted(p for p in ROOT.glob("*.py") if p.name not in {"run_all.py"}) + [
    ROOT / p for p in [
        "SummarizeTexts/utils.py", "SummarizeTexts/DocumentReview.py", "TellMeAStory/utils.py",
        "MultimodelPrompting/utils.py", "ClinicalDocumentAnalysis/utils.py", "QAUsingChromaDB/utils.py",
        "ChromaDB/DataLoadIntoChromaDB.py", "ChromaDB/GetMeAnswersFromDB.py",
        "NewChapters/StructuredOutputs.py", "NewChapters/ToolCalling.py", "NewChapters/AgentWithTools.py",
        "NewChapters/MCPAgent.py", "NewChapters/EvaluatingPrompts.py",
    ]
]

CLAUDE_ONLY = {"NewChapters/StructuredOutputs.py", "NewChapters/ToolCalling.py",
               "NewChapters/AgentWithTools.py", "NewChapters/MCPAgent.py"}


def main(filters):
    sys.path.insert(0, str(ROOT))
    from cep.llm import CLAUDE_MODEL, provider_name

    provider = provider_name()
    model = {"claude": CLAUDE_MODEL}.get(provider) or os.getenv(f"{provider.upper()}_MODEL", "llama3.2")
    out_dir = ROOT / "outputs" / provider
    failed = []
    for script in EXAMPLES:
        rel = script.relative_to(ROOT).as_posix()
        if filters and not any(f.lower() in rel.lower() for f in filters):
            continue
        if provider != "claude" and rel in CLAUDE_ONLY:
            print(f"skipping {rel} (uses Claude-specific features)")
            continue
        print(f"running {rel} ...", flush=True)
        run = subprocess.run([sys.executable, script.name], cwd=script.parent, capture_output=True, text=True, timeout=900)
        target = out_dir / (rel.replace("/", "__").removesuffix(".py") + ".txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        header = f"# {rel} | provider: {provider} | model: {model} | run: {stamp}\n\n"
        target.write_text(header + run.stdout + (f"\n[stderr]\n{run.stderr}" if run.returncode else ""), encoding="utf-8")
        if run.returncode:
            failed.append(rel)
            print(f"  FAILED (exit {run.returncode}): {run.stderr.strip().splitlines()[-1] if run.stderr.strip() else ''}")
    print(f"\nSaved outputs to {out_dir.relative_to(ROOT)}. Failed: {failed or 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
