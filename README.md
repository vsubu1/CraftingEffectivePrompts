# Crafting Effective Prompts: code for the Revised Second Edition (2027)

Every example from the book, updated to current models and libraries. Each script prints its prompt
results, and the outputs shown in the book are saved in [`outputs/`](outputs).

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
```

## Choose a model provider

All examples call one small helper, [`cep/llm.py`](cep/llm.py), so the same code runs on several providers.
Set `LLM_PROVIDER` (default `claude`):

| LLM_PROVIDER | What you need |
|---|---|
| `claude` | `ANTHROPIC_API_KEY` (or `ant auth login`). Model: `claude-opus-5-6`, change with `CLAUDE_MODEL`. |
| `openai` | `OPENAI_API_KEY` and `OPENAI_MODEL` |
| `gemini` | `GEMINI_API_KEY` and `GEMINI_MODEL` |
| `ollama` | A local [Ollama](https://ollama.com) server; `OLLAMA_MODEL` (default `llama3.2`) |

You can put these in a `.env` file (see `ClinicalDocumentAnalysis/.env.sample`). Never commit `.env`.

## Run

```bash
python ZeroShotPrompt.py                 # one example
python run_all.py                        # every example; saves outputs/<provider>/*.txt
streamlit run SummarizeTexts/app.py      # the folder examples also have a Streamlit UI
pytest -q                                # checks every example runs (uses a stand-in model, no key needed)
```

## Examples by chapter

| Chapter | Files |
|---|---|
| Prompt techniques | ZeroShotPrompt, FewShotPrompts, ChainOfThoughtsPrompting, SelfConsistentPrompting, GKPrompting, TreeOfThoughts, PublicSentimentMonitoring |
| Building custom prompts | Translation, TextGeneration, TemperatureControl, LengthControl, ExplicitInstruction, Informativeness, ConstraintHandling, ErrorHandling, HandlingAmbiguity |
| Advanced prompt design | MultiTurnConversationalPrompt, ContextualPrompts, ExploratoryPrompt, QuestionAnswering, MultimodelPrompting/, ExternalKnowledgeExtraction, SummarizeTexts/, MitigatingBiasAndFairness |
| Vector store | ChromaDB/, QAUsingChromaDB/ |
| Hugging Face deployment | TellMeAStory/ (copy the `cep` folder into your Space and add `ANTHROPIC_API_KEY` as a secret) |
| New in the 2nd edition: structured outputs, tools, agents, MCP, evaluation | NewChapters/ (StructuredOutputs, ToolCalling, AgentWithTools, library_mcp_server + MCPAgent, EvaluatingPrompts). All but EvaluatingPrompts use Claude-specific features. |
| Sample use cases | QuestionAnsweringFromPassage, SentimentAnalysis, SummarizeTexts/DocumentReview, ClinicalDocumentAnalysis/ |

### What changed from the first edition

- Llama-2 GGML via CTransformers and the old `langchain.llms.OpenAI` calls are replaced by the provider helper.
- Current Claude models do not accept `temperature`; `TemperatureControl.py` now explains effort levels as well.
- Several examples were rewritten so they really show their technique (few-shot now has examples,
  self-consistency now votes across runs, tree of thoughts now branches and evaluates).
- Structured JSON output (`ask_json`) is used for sentiment, document review and clinical extraction.

## Author

Subramanian Venkataraman
Email: craftingeffectiveprompts@gmail.com
LinkedIn: https://www.linkedin.com/in/subramanianvenkataraman/
