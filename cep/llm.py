"""One small helper so every example in the book runs on the provider you choose.

Pick the provider with the LLM_PROVIDER environment variable:

    claude  (default)  needs ANTHROPIC_API_KEY
    openai             needs OPENAI_API_KEY and OPENAI_MODEL
    gemini             needs GEMINI_API_KEY and GEMINI_MODEL
    ollama             needs a local Ollama server (OLLAMA_MODEL, default llama3.2)

The examples only call four functions: ask(), chat(), ask_json() and
ask_about_image(). Everything provider-specific stays in this file.
"""
from __future__ import annotations

import base64
import json
import mimetypes
import os
from pathlib import Path

try:  # load a .env file if python-dotenv is installed
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-opus-5-6")
DEFAULT_MAX_TOKENS = 4000


def provider_name() -> str:
    return os.getenv("LLM_PROVIDER", "claude").strip().lower()


def _need(var: str) -> str:
    value = os.getenv(var)
    if not value:
        raise RuntimeError(f"Set the {var} environment variable for provider '{provider_name()}'.")
    return value


# ---------------------------------------------------------------- Claude
def _claude(messages, system, max_tokens, temperature, effort, schema):
    import anthropic

    client = anthropic.Anthropic()
    if temperature is not None:
        # Current Claude models choose their own sampling; depth and spend are
        # controlled with "effort" instead (see Chapter "Temperature and effort").
        effort = effort or ("low" if temperature <= 0.3 else "high")
    output_config = {"effort": effort or "medium"}
    if schema is not None:
        output_config["format"] = {"type": "json_schema", "schema": schema}
    kwargs = dict(
        model=CLAUDE_MODEL,
        max_tokens=max_tokens,
        messages=messages,
        output_config=output_config,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",  # if a request is declined, the API retries it on a fallback model
    )
    if system:
        kwargs["system"] = system
    response = client.beta.messages.create(**kwargs)
    if response.stop_reason == "refusal":
        raise RuntimeError("The model declined this request.")
    if response.stop_reason == "schema_enforcement_failed":
        raise RuntimeError("The reply did not match the JSON schema; please run again.")
    return "".join(b.text for b in response.content if b.type == "text").strip()


def _claude_content(part):
    if part["type"] == "text":
        return {"type": "text", "text": part["text"]}
    return {
        "type": "image",
        "source": {"type": "base64", "media_type": part["media_type"], "data": part["data"]},
    }


# ---------------------------------------------------------------- OpenAI
def _openai(messages, system, max_tokens, temperature, effort, schema):
    from openai import OpenAI

    client = OpenAI()
    items = []
    for m in messages:
        content = m["content"]
        if isinstance(content, list):
            content = [
                {"type": "input_text", "text": p["text"]}
                if p["type"] == "text"
                else {"type": "input_image", "image_url": f"data:{p['media_type']};base64,{p['data']}"}
                for p in content
            ]
        items.append({"role": m["role"], "content": content})
    kwargs = dict(model=_need("OPENAI_MODEL"), input=items, max_output_tokens=max_tokens)
    if system:
        kwargs["instructions"] = system
    if temperature is not None:
        kwargs["temperature"] = temperature
    if schema is not None:
        kwargs["text"] = {"format": {"type": "json_schema", "name": "answer", "schema": schema, "strict": True}}
    return client.responses.create(**kwargs).output_text.strip()


# ---------------------------------------------------------------- Gemini
def _gemini(messages, system, max_tokens, temperature, effort, schema):
    from google import genai
    from google.genai import types

    client = genai.Client()
    contents = []
    for m in messages:
        parts = m["content"] if isinstance(m["content"], list) else [{"type": "text", "text": m["content"]}]
        contents.append(
            types.Content(
                role="model" if m["role"] == "assistant" else "user",
                parts=[
                    types.Part.from_text(text=p["text"])
                    if p["type"] == "text"
                    else types.Part.from_bytes(data=base64.b64decode(p["data"]), mime_type=p["media_type"])
                    for p in parts
                ],
            )
        )
    config = types.GenerateContentConfig(
        system_instruction=system, temperature=temperature, max_output_tokens=max_tokens
    )
    if schema is not None:
        config.response_mime_type = "application/json"
        config.response_json_schema = schema
    return client.models.generate_content(model=_need("GEMINI_MODEL"), contents=contents, config=config).text.strip()


# ---------------------------------------------------------------- Ollama
def _ollama(messages, system, max_tokens, temperature, effort, schema):
    import ollama

    msgs = [{"role": "system", "content": system}] if system else []
    for m in messages:
        if isinstance(m["content"], list):
            text = " ".join(p["text"] for p in m["content"] if p["type"] == "text")
            images = [p["data"] for p in m["content"] if p["type"] == "image"]
            msgs.append({"role": m["role"], "content": text, "images": images})
        else:
            msgs.append(m)
    options = {"num_predict": max_tokens}
    if temperature is not None:
        options["temperature"] = temperature
    reply = ollama.chat(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"), messages=msgs, options=options, format=schema
    )
    return reply["message"]["content"].strip()


_PROVIDERS = {"claude": _claude, "openai": _openai, "gemini": _gemini, "ollama": _ollama}


def chat(messages, system=None, max_tokens=DEFAULT_MAX_TOKENS, temperature=None, effort=None, schema=None) -> str:
    """Send a whole conversation (a list of {"role", "content"} dicts) and return the reply text."""
    provider = provider_name()
    if provider not in _PROVIDERS:
        raise ValueError(f"Unknown LLM_PROVIDER '{provider}'. Use one of: {', '.join(_PROVIDERS)}.")
    if provider == "claude":
        messages = [
            {**m, "content": [_claude_content(p) for p in m["content"]]} if isinstance(m["content"], list) else m
            for m in messages
        ]
    return _PROVIDERS[provider](messages, system, max_tokens, temperature, effort, schema)


def ask(prompt: str, system=None, max_tokens=DEFAULT_MAX_TOKENS, temperature=None, effort=None) -> str:
    """Send one prompt and return the reply text."""
    return chat([{"role": "user", "content": prompt}], system, max_tokens, temperature, effort)


def ask_json(prompt: str, schema: dict, system=None, max_tokens=DEFAULT_MAX_TOKENS):
    """Ask for an answer that matches a JSON schema and return it as a Python object."""
    text = chat([{"role": "user", "content": prompt}], system, max_tokens, schema=schema)
    return json.loads(text)


def ask_about_image(image_path, prompt: str, system=None, max_tokens=DEFAULT_MAX_TOKENS) -> str:
    """Send an image file with a question about it."""
    path = Path(image_path)
    media_type = mimetypes.guess_type(path.name)[0] or "image/png"
    data = base64.standard_b64encode(path.read_bytes()).decode()
    content = [{"type": "image", "media_type": media_type, "data": data}, {"type": "text", "text": prompt}]
    return chat([{"role": "user", "content": content}], system, max_tokens)
