import os
from typing import Optional

try:
    import openai
except ImportError:  # pragma: no cover
    openai = None

try:
    from transformers import pipeline
except ImportError:  # pragma: no cover
    pipeline = None

try:
    from huggingface_hub import InferenceApi
except ImportError:  # pragma: no cover
    InferenceApi = None

DEFAULT_OPENAI_MODEL = "gpt-3.5-turbo"
DEFAULT_HF_MODEL = "google/flan-t5-small"


def _generate_openai_summary(prompt: str, model: str, max_tokens: int) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if openai is None or not api_key:
        return ""

    openai.api_key = api_key
    response = openai.ChatCompletion.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are an expert genomics summarizer."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=max_tokens,
        temperature=0.2,
    )
    choice = response.choices[0]
    return choice.message["content"].strip()


def _generate_hf_summary(prompt: str, model: str, max_tokens: int) -> str:
    if pipeline is None:
        return ""

    text_generator = pipeline(
        "text2text-generation",
        model=model,
        device=-1,
        max_length=max_tokens + 32,
        do_sample=False,
    )
    output = text_generator(prompt, truncation=True, max_new_tokens=max_tokens)
    if not output:
        return ""
    return output[0]["generated_text"].strip()


def _generate_hf_inference_summary(prompt: str, model: str, max_tokens: int) -> str:
    if InferenceApi is None:
        return ""

    api_token = os.getenv("HUGGINGFACE_API_KEY")
    if not api_token:
        return ""

    try:
        inference = InferenceApi(repo_id=model, token=api_token)
        response = inference(prompt, max_new_tokens=max_tokens)
        if isinstance(response, dict) and "generated_text" in response:
            return response["generated_text"].strip()
        if isinstance(response, list) and response:
            return response[0].get("generated_text", "").strip()
    except Exception:
        return ""

    return ""


def generate_llm_summary(
    prompt: str,
    model: str = DEFAULT_OPENAI_MODEL,
    max_tokens: int = 256,
) -> str:
    if openai is not None and os.getenv("OPENAI_API_KEY"):
        summary = _generate_openai_summary(prompt, model, max_tokens)
        if summary:
            return summary

    hf_model = os.getenv("HUGGINGFACE_MODEL", DEFAULT_HF_MODEL)
    if os.getenv("HUGGINGFACE_API_KEY") and HfApi is not None:
        summary = _generate_hf_inference_summary(prompt, hf_model, max_tokens)
        if summary:
            return summary

    if pipeline is not None:
        summary = _generate_hf_summary(prompt, hf_model, max_tokens)
        if summary:
            return summary

    return (
        "LLM integration is not available. "
        "Install OpenAI, Hugging Face Transformers, or set HUGGINGFACE_API_KEY to enable augmentation."
    )
