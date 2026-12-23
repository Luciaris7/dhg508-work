"""Reproduce the Week 2 OCR on the archived placard. One billable request."""
import base64
import hashlib
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
PROMPT = (
    "Read the main printed placard held by the vendor in this photograph. "
    "Transcribe only the text printed on that placard, including the small "
    "imprint. Preserve capitalisation and line breaks. Mark unreadable text "
    "with [?]. Ignore all other objects and print. No explanation or Markdown."
)


def main():
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not key:
        sys.exit("Set DEEPSEEK_API_KEY in the environment first.")
    image = (ROOT / "sources/raw/poster.jpg").read_bytes()
    uri = "data:image/jpeg;base64," + base64.b64encode(image).decode("ascii")
    payload = {
        "model": "deepseek-flash",
        "thinking": {"type": "disabled"},
        "temperature": 0,
        "max_tokens": 160,
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": PROMPT},
            {"type": "image_url", "image_url": {"url": uri}},
        ]}],
    }
    request = Request(
        "https://api.deepseek.com/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=60) as response:
            result = json.load(response)
    except HTTPError as exc:
        sys.exit(f"DeepSeek returned HTTP {exc.code}. No transcription saved.")
    except URLError:
        sys.exit("Unable to reach DeepSeek. Check the network before retrying.")
    choice = result["choices"][0]
    raw = choice["message"]["content"]
    if choice.get("finish_reason") != "stop" or not raw.strip():
        sys.exit("Incomplete response. Do not use this as a transcription.")
    checked = (ROOT / "sources/processed/poster.txt").read_text(encoding="utf-8-sig")
    report = {
        "model": result["model"],
        "created_unix": result["created"],
        "image_sha256": hashlib.sha256(image).hexdigest(),
        "finish_reason": choice["finish_reason"],
        "prompt_tokens": result["usage"]["prompt_tokens"],
        "completion_tokens": result["usage"]["completion_tokens"],
        "transcription": raw,
        "matches_checked_lines": raw.strip().splitlines() == checked.strip().splitlines(),
    }
    print(json.dumps(report, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
