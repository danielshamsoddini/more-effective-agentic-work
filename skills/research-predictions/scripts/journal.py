"""Keep a private, append-only research prediction journal. Python 3.9+."""

import argparse
import json
import os
import sys
from datetime import date
from pathlib import Path

DEFAULT = Path.home() / ".research-journal" / "research-predictions.jsonl"
FIELDS = {
    "question": ("project", "question", "review"),
    "forecast": ("by", "prediction", "exposure"),
    "note": ("text",),
    "outcome": ("verdict", "evidence", "lesson"),
}


def check(event, history):
    if not isinstance(event, dict) or not isinstance(event.get("type"), str):
        raise ValueError("expected an event object with a type")
    kind = event["type"]
    if kind not in FIELDS:
        raise ValueError("unknown event type")
    for key in ("id", "date", *FIELDS[kind]):
        if not isinstance(event.get(key), str) or not event[key].strip():
            raise ValueError(f"missing or empty {key}")
    date.fromisoformat(event["date"])
    if kind == "question" and history:
        raise ValueError("ID already exists")
    if not history and kind != "question":
        raise ValueError("unknown ID")
    if event in history:
        raise ValueError("duplicate event")
    if kind == "forecast":
        if any(row["type"] == "outcome" for row in history):
            raise ValueError("outcome already recorded, use a note")
        if event["exposure"] not in ("blind", "informed", "unknown"):
            raise ValueError("invalid exposure")
        p = event.get("p_yes")
        if p is not None and (type(p) not in (int, float) or not 0 <= p <= 1):
            raise ValueError("p_yes must be a probability between 0 and 1")
    if kind == "outcome" and event["verdict"] not in ("yes", "no", "inconclusive", "abandoned"):
        raise ValueError("invalid verdict")


def read(path):
    groups = {}
    with path.open(encoding="utf-8") as source:
        for number, line in enumerate(source, 1):
            try:
                row = json.loads(line)
                key = row.get("id") if isinstance(row, dict) else None
                if not isinstance(key, str):
                    raise ValueError("missing ID")
                check(row, groups.setdefault(key, []))
                groups[key].append(row)
            except ValueError as error:
                raise ValueError(f"line {number}: {error}") from error
    return groups


def append(path, rows):
    if not rows or not all(isinstance(row, dict) for row in rows):
        raise ValueError("supply one or more JSON objects, one per line")
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = path.with_name(path.name + ".lock")
    lock.touch(exist_ok=False, mode=0o600)
    try:
        if path.is_symlink():
            raise ValueError("use the private file's real path")
        groups = read(path) if path.exists() else {}
        for row in rows:
            key = row.get("id")
            if not isinstance(key, str):
                raise ValueError("missing ID")
            history = groups.setdefault(key, [])
            check(row, history)
            history.append(row)
        payload = "".join(json.dumps(r, ensure_ascii=False, allow_nan=False) + "\n" for r in rows)
        with open(path, "a+b", opener=lambda name, flags: os.open(name, flags, 0o600)) as target:
            if target.tell():
                target.seek(-1, os.SEEK_END)
                if target.read(1) != b"\n":
                    payload = "\n" + payload
            target.write(payload.encode("utf-8"))
            target.flush()
            os.fsync(target.fileno())
        if read(path) != groups:
            raise ValueError("read-back verification failed")
    finally:
        lock.unlink()


def pending(groups):
    for key, history in groups.items():
        results = [r for r in history if r["type"] == "outcome"]
        if not results or results[-1]["verdict"] == "inconclusive":
            yield key, history[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=DEFAULT)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("open").add_argument("--project")
    commands.add_parser("show").add_argument("id")
    commands.add_parser("append", help="read JSON lines from standard input")
    args = parser.parse_args()
    path = args.file.expanduser()
    try:
        if args.command == "append":
            rows = [json.loads(line) for line in sys.stdin if line.strip()]
            append(path, rows)
            print("Verified", len(rows), "events in", path, "for", *dict.fromkeys(r["id"] for r in rows))
            return
        groups = read(path)
        if args.command == "show":
            if args.id not in groups:
                raise ValueError("unknown ID")
            print(json.dumps(groups[args.id], indent=2, ensure_ascii=False))
        else:
            for key, row in pending(groups):
                if not args.project or args.project == row["project"]:
                    print(key, row["project"], row["question"], "Review when", row["review"])
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
