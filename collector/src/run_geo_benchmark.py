#!/usr/bin/env python3
"""Run the versioned ProductBench GEO prompt library against fixed provider APIs."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import uuid

ROOT = Path(__file__).resolve().parents[2]
PROMPT_FILE = ROOT / "collector/prompts/prompts.v1.json"
OUTPUT_DIR = ROOT / "artifacts/geo-runs"
TIMEOUT_SECONDS = 90
MAX_RESPONSE_BYTES = 2 * 1024 * 1024

PROVIDERS = {
    "groq": {
        "model": "openai/gpt-oss-120b",
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "key_env": "GROQ_API_KEY",
    },
    "cloudflare": {
        "model": "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
        "key_env": "CLOUDFLARE_API_TOKEN",
    },
    "cohere": {
        "model": "command-r7b-12-2024",
        "url": "https://api.cohere.com/v2/chat",
        "key_env": "COHERE_API_KEY",
    },
}


def post_json(url: str, headers: dict[str, str], body: dict) -> dict:
    data = json.dumps(body).encode("utf-8")
    request = Request(url, data=data, headers={**headers, "Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            raw = response.read(MAX_RESPONSE_BYTES + 1)
            if len(raw) > MAX_RESPONSE_BYTES:
                raise RuntimeError("API response exceeded 2 MiB limit")
            return json.loads(raw.decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read(8192).decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code}: {detail}") from exc
    except (URLError, TimeoutError, OSError) as exc:
        raise RuntimeError(f"Network error: {exc}") from exc


def call_provider(provider: str, prompt: str, system_prompt: str) -> tuple[str, dict]:
    cfg = PROVIDERS[provider]
    api_key = os.environ[cfg["key_env"]]

    if provider == "groq":
        # GPT-OSS on Groq uses its model default temperature; record that explicitly.
        body = {
            "model": cfg["model"],
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            "max_completion_tokens": 700,
        }
        response = post_json(
            cfg["url"],
            {"Authorization": f"Bearer {api_key}"},
            body,
        )
        text = response["choices"][0]["message"]["content"]
        settings = {"max_completion_tokens": 700, "temperature": "provider_default"}
    elif provider == "cloudflare":
        account_id = os.environ["CLOUDFLARE_ACCOUNT_ID"]
        url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/{cfg['model']}"
        body = {
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": 700,
            "temperature": 0,
        }
        response = post_json(url, {"Authorization": f"Bearer {api_key}"}, body)
        text = response["result"]["response"]
        settings = {"max_tokens": 700, "temperature": 0}
    else:
        body = {
            "model": cfg["model"],
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": 700,
            "temperature": 0,
        }
        response = post_json(
            cfg["url"],
            {"Authorization": f"Bearer {api_key}"},
            body,
        )
        blocks = response["message"]["content"]
        text = "\n".join(block.get("text", "") for block in blocks if block.get("type") == "text")
        settings = {"max_tokens": 700, "temperature": 0}

    if not isinstance(text, str) or not text.strip():
        raise RuntimeError("Provider returned an empty or unsupported text response")
    return text, settings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repetitions", type=int, default=1, choices=(1, 2, 3))
    parser.add_argument("--validate-only", action="store_true", help="Validate the prompt library without calling APIs")
    args = parser.parse_args()

    library = json.loads(PROMPT_FILE.read_text(encoding="utf-8"))
    prompts = library["prompts"]
    if not prompts or len({p["prompt_id"] for p in prompts}) != len(prompts):
        raise ValueError("Prompt library is empty or contains duplicate prompt IDs")
    if not library.get("shared_system_prompt") or not library.get("shared_system_prompt_version"):
        raise ValueError("Shared system prompt or version is missing")

    print(f"Library {library['library_version']}: {len(prompts)} prompts")
    print("Providers: " + ", ".join(f"{name}={cfg['model']}" for name, cfg in PROVIDERS.items()))
    print(f"Repetitions: {args.repetitions}; planned requests: {len(prompts) * len(PROVIDERS) * args.repetitions}")
    if args.validate_only:
        print("Validation passed; no API calls made.")
        return 0

    required = [cfg["key_env"] for cfg in PROVIDERS.values()]
    required.append("CLOUDFLARE_ACCOUNT_ID")
    missing = [name for name in required if not os.environ.get(name)]
    if missing:
        print("Missing required environment variables: " + ", ".join(missing), file=sys.stderr)
        return 2

    cycle_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output = OUTPUT_DIR / f"geo-{cycle_id}.jsonl"
    failures = 0
    completed = 0

    with output.open("w", encoding="utf-8") as stream:
        for repetition in range(1, args.repetitions + 1):
            for prompt in prompts:
                for provider, cfg in PROVIDERS.items():
                    started = datetime.now(timezone.utc)
                    record = {
                        "schema_version": "1.0.0",
                        "cycle_id": cycle_id,
                        "repetition": repetition,
                        "prompt_library_id": library["library_id"],
                        "prompt_library_version": library["library_version"],
                        "prompt_id": prompt["prompt_id"],
                        "prompt_version": prompt["version"],
                        "prompt_category": prompt["category"],
                        "brand_cues": prompt["brand_cues"],
                        "capability_ids": prompt["capability_ids"],
                        "system_prompt_version": library["shared_system_prompt_version"],
                        "provider": provider,
                        "model": cfg["model"],
                        "experiment_mode": "baseline_no_search",
                        "started_at_utc": started.isoformat(),
                        "completed_at_utc": None,
                        "latency_seconds": None,
                        "generation_settings": None,
                        "status": "error",
                        "response_text": None,
                        "error": None,
                    }
                    try:
                        text, settings = call_provider(
                            provider,
                            prompt["prompt_text"],
                            library["shared_system_prompt"],
                        )
                        record["response_text"] = text
                        record["generation_settings"] = settings
                        record["status"] = "success"
                        completed += 1
                        print(f"OK {prompt['prompt_id']} {provider} repetition={repetition}")
                    except Exception as exc:  # retain failures in the run record
                        record["error"] = str(exc)[:2000]
                        failures += 1
                        print(f"ERROR {prompt['prompt_id']} {provider}: {exc}", file=sys.stderr)
                    finished = datetime.now(timezone.utc)
                    record["completed_at_utc"] = finished.isoformat()
                    record["latency_seconds"] = round((finished - started).total_seconds(), 3)
                    stream.write(json.dumps(record, ensure_ascii=False) + "\n")
                    stream.flush()
                    time.sleep(0.5)

    print(f"Cycle: {cycle_id}")
    print(f"Output: {output}")
    print(f"Successful: {completed}; failed: {failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
