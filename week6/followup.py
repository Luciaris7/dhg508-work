"""Reopen one typed citation and its immediate context. No model, no keys."""
from pathlib import Path
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "week5" / "app"))
import archive

DB = ROOT / "week3&4" / "history.db"


def passage(code, path, locator, extra, label=None):
    bounds = re.fullmatch(r"L([0-9]+)(?:-L?([0-9]+))?", locator)
    if not bounds:
        raise ValueError("No checkable line span in this record.")
    start, end = int(bounds[1]), int(bounds[2] or bounds[1])
    lines = (DB.parent / path).read_text(encoding="utf-8-sig").splitlines()
    if not 1 <= start <= end <= len(lines):
        raise ValueError("Locator outside source.")
    span = "\n".join(lines[start - 1:end])
    digest = hashlib.sha256(span.encode("utf-8")).hexdigest()
    key = f"{code}:L{start}-{end}@{digest}"
    if label is None:
        out = ["Source passage only. Multiple events may cite these lines."]
    else:
        out = list(label)
    out += [key, "Quoted span follows. A + marks additional lines outside this citation."]
    for n in range(start, min(end + extra, len(lines)) + 1):
        out.append(f"{'+' if n > end else ' '}L{n} {lines[n-1]}")
    return key, "\n".join(out)


def follow(ref, extra=0):
    if type(extra) is not int or not 0 <= extra <= 60:
        raise ValueError("Request 0 to 60 lines of additional context.")
    saved = re.fullmatch(r"([A-Z][A-Z0-9]{1,24}):(L[1-9][0-9]{0,7}-[1-9][0-9]{0,7})@[0-9a-f]{64}", ref)
    if saved:
        code, locator = saved.groups()
        rows = archive.run(
            f"SELECT local_path FROM sources WHERE code='{code}'", path=DB,
        )["rows"]
        if len(rows) != 1 or not (DB.parent / rows[0]["local_path"]).is_file():
            raise LookupError("No unique text source for this citation.")
        current, result = passage(code, rows[0]["local_path"], locator, extra)
        if current != ref:
            raise ValueError("Cited text changed. Check the source edition and line numbers.")
        return result
    match = re.fullmatch(r"(event|image):([1-9]\d{0,6})", ref)
    if not match:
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
    label = (f"{ref} | {item['code']} | {item['locator']}", item["event"])
    return passage(item["code"], item["local_path"], item["locator"], extra, label)[1]


if __name__ == "__main__":
    try:
        print(follow(sys.argv[1] if len(sys.argv) > 1 else "event:97",
                     int(sys.argv[2]) if len(sys.argv) > 2 else 40))
    except (LookupError, ValueError) as error:
        raise SystemExit(str(error))
