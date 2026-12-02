"""Small OpenAI-compatible API smoke test, separate from the lab's TODOs.

Configure .env locally, then run:
    python -X utf8 check_provider.py
    python -X utf8 check_provider.py --tier fast

Makes one request without cache, corpus, web search, or tools. Never prints the
key, request headers, provider error body, or generated text. This tests API
connectivity and JSON output, not retrieval quality or benchmark accuracy.
"""
from __future__ import annotations

import argparse
import os
import time

from kb import config, llm


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tier", choices=("strong", "fast"), default="strong")
    args = parser.parse_args()
    if config.LLM_PROVIDER != "openai":
        print("[NOT READY] Set LLM_PROVIDER=openai in .env first.")
        return 2
    mode = os.getenv("OPENAI_API_MODE", "chat_completions").strip().lower()
    if mode not in {"chat_completions", "responses"}:
        print("[NOT READY] OPENAI_API_MODE must be chat_completions or responses.")
        return 2
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key or "*" in key:
        print("[NOT READY] Enter the complete key locally in .env; never send it in chat.")
        return 2

    model = config.MODEL_STRONG if args.tier == "strong" else config.MODEL_FAST
    started = time.perf_counter()
    try:
        text, tokens_in, tokens_out = llm._openai(
            model, "This is a connectivity test. Return only valid JSON. Do not use tools.",
            'Return exactly this JSON object, without markdown: {"ok": true}', 256,
        )
    except Exception as exc:
        status = getattr(exc, "status_code", None)
        suffix = f"; HTTP {status}" if isinstance(status, int) else ""
        print(f"[FAILED] {type(exc).__name__}{suffix}. Error details hidden to protect secrets.")
        if status == 401:
            print("Check key validity and the configured endpoint locally.")
        elif status == 403:
            print("Ask the provider whether this key permits direct Python API access.")
            print("Do not impersonate an allowed coding client to bypass restrictions.")
        elif status == 429:
            print("Check quota and rate limits before retrying.")
        return 1

    payload = llm.parse_json(text, default=None)
    valid = isinstance(payload, dict) and payload.get("ok") is True
    print(f"[RECEIVED] model={model}; API={mode}; seconds={time.perf_counter() - started:.2f}")
    print(f"[TOKENS] input={tokens_in}; output={tokens_out}")
    print("[OK] JSON response validated." if valid else "[FAILED] Unexpected JSON response.")
    return 0 if valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
