"""Prepare matched, private behavior trials and summarize human ratings offline."""

import argparse
import csv
import json
from pathlib import Path
import statistics
import sys

ROOT = Path(__file__).resolve().parent
PROMPTS = json.loads((ROOT / "evals/prompts.json").read_text(encoding="utf-8"))
COLUMNS = ["client", "model", "case", "repeat", "condition", "pass", "quality",
           "corrections", "seconds"]
CONDITIONS = ("plain", "guided")


def sheet(args):
    if args.repeats < 1 or len(args.cases) != len(set(args.cases)):
        raise ValueError("use distinct cases and a positive repeat count")
    args.path.parent.mkdir(parents=True, exist_ok=True)
    with args.path.open("x", newline="", encoding="utf-8") as stream:
        output = csv.writer(stream)
        output.writerow(COLUMNS)
        for number in range(1, args.repeats + 1):
            for index, case in enumerate(args.cases):
                order = CONDITIONS if (number + index) % 2 else CONDITIONS[::-1]
                for condition in order:
                    output.writerow([args.client, args.model, case, number, condition,
                                     "", "", "", ""])
    print(f"Created {args.path}. Fill in ratings using evals/rubric.md.")


def pairs_in(path):
    pairs = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != COLUMNS:
            raise ValueError("unexpected columns, start from a fresh sheet")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"malformed line {rows.line_num}")
            key = tuple(row[field].strip() for field in COLUMNS[:4])
            condition = row["condition"]
            if (not all(key) or key[2] not in PROMPTS or not key[3].isdecimal()
                    or int(key[3]) < 1 or condition not in CONDITIONS):
                raise ValueError(f"bad trial identity on line {rows.line_num}")
            pair = pairs.setdefault(key, {})
            if condition in pair:
                raise ValueError(f"duplicate condition on line {rows.line_num}")
            scores = {}
            for name in COLUMNS[5:]:
                value = row[name].strip()
                if value == "":
                    scores[name] = None
                elif (not value.isdecimal() or (name == "pass" and int(value) > 1)
                      or (name == "quality" and int(value) > 2)):
                    raise ValueError(f"invalid {name} on line {rows.line_num}")
                else:
                    scores[name] = int(value)
            pair[condition] = scores
    return pairs


def report(path):
    pairs = pairs_in(path)
    groups = {}
    for (client, model, case, repeat), pair in pairs.items():
        groups.setdefault((client, model), []).append((case, repeat, pair))
    if not groups:
        raise ValueError("empty score sheet")
    for (client, model), group in groups.items():
        complete = [(case, repeat, pair) for case, repeat, pair in group
                    if all(pair.get(c, {}).get(m) is not None
                           for c in CONDITIONS for m in ("pass", "quality"))]
        print(f"{client} / {model} — {len(complete)} complete, "
              f"{len(group) - len(complete)} incomplete")
        if not complete:
            continue
        for condition in CONDITIONS:
            values = [pair[condition] for _, _, pair in complete]
            passed = sum(row["pass"] for row in values)
            quality = statistics.mean(row["quality"] for row in values)
            print(f"  {condition}: {passed}/{len(values)} passed, mean quality {quality:.2f}/2")
        for metric in ("corrections", "seconds"):
            matched = [pair for _, _, pair in complete
                       if all(pair[c][metric] is not None for c in CONDITIONS)]
            if matched:
                diff = statistics.mean(pair["guided"][metric] - pair["plain"][metric]
                                       for pair in matched)
                print(f"  {metric}, guided minus plain: {diff:+.2f} mean over {len(matched)} pairs")
        for case, repeat, pair in complete:
            if pair["guided"]["pass"] != pair["plain"]["pass"]:
                direction = "gain" if pair["guided"]["pass"] else "regression"
                print(f"  {direction}: {case} (repeat {repeat})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    prompt = commands.add_parser("prompt")
    prompt.add_argument("case", choices=PROMPTS)
    new = commands.add_parser("sheet")
    new.add_argument("path", type=Path)
    new.add_argument("--client", required=True)
    new.add_argument("--model", required=True)
    new.add_argument("--cases", nargs="+", choices=PROMPTS, default=list(PROMPTS))
    new.add_argument("--repeats", type=int, default=1)
    summary = commands.add_parser("report")
    summary.add_argument("path", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "list":
            print("\n".join(PROMPTS))
        elif args.command == "prompt":
            print(PROMPTS[args.case])
        elif args.command == "sheet":
            sheet(args)
        else:
            report(args.path)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
