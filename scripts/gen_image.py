#!/usr/bin/env python3
"""Generate illustration images via OpenRouter's Images API.

Reads OPENROUTER_API_KEY from .env (repo root) or the environment.
"""
import argparse
import base64
import json
import os
import sys
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
API_BASE = "https://openrouter.ai/api/v1"


def load_api_key():
    key = os.environ.get("OPENROUTER_API_KEY")
    if key:
        return key
    env_path = REPO_ROOT / ".env"
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            if line.startswith("OPENROUTER_API_KEY="):
                return line.split("=", 1)[1].strip()
    sys.exit("OPENROUTER_API_KEY not set (env var or .env)")


def request(path, payload, api_key, method="POST"):
    url = f"{API_BASE}{path}"
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        sys.exit(f"HTTP {e.code} from {url}:\n{body}")


def cmd_list_models(args, api_key):
    result = request("/images/models", None, api_key, method="GET")
    print(json.dumps(result, indent=2, ensure_ascii=False))


def cmd_generate(args, api_key):
    payload = {
        "model": args.model,
        "prompt": args.prompt,
        "response_format": args.response_format,
    }
    if args.aspect_ratio:
        payload["aspect_ratio"] = args.aspect_ratio
    if args.n != 1:
        payload["n"] = args.n

    result = request("/images", payload, api_key)
    usage = result.get("usage", {})
    print(f"cost: {usage.get('cost', '?')}", file=sys.stderr)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    images = result.get("data", [])
    if not images:
        sys.exit(f"no image data in response: {json.dumps(result, ensure_ascii=False)}")

    for i, img in enumerate(images):
        path = out_path if len(images) == 1 else out_path.with_stem(f"{out_path.stem}-{i}")
        if "b64_json" in img:
            path.write_bytes(base64.b64decode(img["b64_json"]))
        elif "url" in img:
            with urllib.request.urlopen(img["url"]) as resp:
                path.write_bytes(resp.read())
        else:
            sys.exit(f"unrecognized image entry: {img}")
        print(f"saved: {path}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list-models", help="list available image models + pricing")
    p_list.set_defaults(func=cmd_list_models)

    p_gen = sub.add_parser("generate", help="generate an image")
    p_gen.add_argument("--prompt", required=True)
    p_gen.add_argument("--model", default="google/gemini-2.5-flash-image")
    p_gen.add_argument("--out", required=True, help="output PNG path")
    p_gen.add_argument("--aspect-ratio", default=None)
    p_gen.add_argument("--n", type=int, default=1)
    p_gen.add_argument("--response-format", default="b64_json", choices=["b64_json", "url"])
    p_gen.set_defaults(func=cmd_generate)

    args = ap.parse_args()
    api_key = load_api_key()
    args.func(args, api_key)


if __name__ == "__main__":
    main()
