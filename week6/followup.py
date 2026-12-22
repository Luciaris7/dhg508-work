"""Reopen one typed citation and its immediate context. No model, no keys."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "week5" / "app"))
import archive

DB = ROOT / "week3&4" / "history.db"


def follow(ref, extra=0):
    match = re.fullmatch(r"(event|image):([1-9]\d{0,6})", ref)
    if not match or not isinstance(extra, int) or not 0 <= extra <= 60:
        raise ValueError("Use event:97 or image:6, then 0–60 lines of context.")
    kind, key = match.groups()
    table = {"event": "events", "image": "images"}[kind]
    rows = archive.run(
        f"SELECT t.*,s.code,s.local_path FROM {table} t "
        f"JOIN sources s ON s.id=t.source_id WHERE t.id={int(key)}",
        path=DB,
    )["rows"]
    if not rows:
        raise LookupError(f"{ref} is absent from {table}. No other table was searched.")
    item = rows[0]
    if kind == "image":
        return f"{ref} | {item['caption']}\n{item['commons_url']}\n{item['local_path']}{item['file']}"
    bounds = re.fullmatch(r"L(\d+)(?:-L?(\d+))?", item["locator"])
    if not bounds:
        raise ValueError("No checkable line span in this record.")
    start, end = int(bounds[1]), int(bounds[2] or bounds[1])
    lines = (DB.parent / item["local_path"]).read_text(encoding="utf-8-sig").splitlines()
    if not 1 <= start <= end <= len(lines):
        raise ValueError("Locator outside source.")
    out = [f"{ref} | {item['code']} | {item['locator']}", item["event"],
           "Quoted span follows. A + marks additional lines outside this citation."]
    for n in range(start, min(end + extra, len(lines)) + 1):
        out.append(f"{'+' if n > end else ' '}L{n} {lines[n-1]}")
    return "\n".join(out)


if __name__ == "__main__":
    try:
        print(follow(sys.argv[1] if len(sys.argv) > 1 else "event:97",
                     int(sys.argv[2]) if len(sys.argv) > 2 else 40))
    except (LookupError, ValueError) as error:
        raise SystemExit(str(error))
