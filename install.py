"""Install portable instructions and skills into selected local clients. Preview by default."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
CLIENTS = ("codex", "claude", "antigravity")
TAG = b"<!-- more-effective-agentic-work:"
START = TAG + b"begin "
END = TAG + b"end -->\n"
FOOTER = TAG + b"skill "
MODE_SUFFIX = {
    "auto": b"",
    **{
        mode: (f"\n## Local default\n\nFor this client, prefer {mode} mode. "
               "If genuinely unsure which mode to use, ask me before choosing.\n").encode()
        for mode in ("research", "startup")
    },
}
LEGACY_SUFFIX = {
    mode: f"\n## Local default\n\nFor ambiguous research or startup work, prefer {mode} mode.\n".encode()
    for mode in ("research", "startup")
}


def digest(data):
    return hashlib.sha256(data).hexdigest().encode("ascii")


def targets(home):
    codex = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
    claude = Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude").expanduser()
    gemini = home / ".gemini"
    return {
        "codex": (codex / "AGENTS.md", home / ".agents" / "skills"),
        "claude": (claude / "CLAUDE.md", claude / "skills"),
        "antigravity": (gemini / "AGENTS.md", gemini / "config" / "skills"),
    }


def profile_update(old, body, remove, mode=None):
    """Preserve content outside our block, including original trailing whitespace."""
    before, after = old or b"", b""
    kind = b"new" if old is None else b"append"
    if TAG in before:
        head, _, tail = before.partition(START)
        header, sep, tail = tail.partition(b" -->\n")
        previous, close, after = tail.partition(END)
        kind, _, signature = header.partition(b" ")
        if (before.count(TAG) != 2 or not sep or not close
                or kind not in (b"new", b"append") or signature != digest(previous)):
            raise ValueError("managed instructions changed or markers damaged")
        if mode is None:
            # Preserve each client's choice on a routine update, including mixed installs.
            mode = next((key for key, legacy in LEGACY_SUFFIX.items()
                         if previous.endswith((legacy, MODE_SUFFIX[key]))), "auto")
        before = head
        if kind == b"append":
            if not head.endswith(b"\n\n"):
                raise ValueError("managed separator changed")
            before = head[:-2]
    elif remove:
        return old
    if remove:
        return (before + after) if kind == b"append" or before or after else None
    body += MODE_SUFFIX[mode or "auto"]
    padding = b"\n\n" if kind == b"append" else b""
    return before + padding + START + kind + b" " + digest(body) + b" -->\n" + body + END + after


def skill_update(old, body, remove):
    if old is not None:
        previous, marker, tail = old.rpartition(FOOTER)
        if not marker or tail != digest(previous) + b" -->\n":
            raise ValueError("skill belongs to another source or has local edits")
    if remove:
        return None
    return body + FOOTER + digest(body) + b" -->\n"


def read(path):
    if path.is_symlink():
        raise ValueError("will not replace a symbolic link")
    if not path.exists():
        return None
    if not path.is_file() or path.stat().st_nlink != 1:
        raise ValueError("expected a regular, unshared file")
    return path.read_bytes()


def plan(clients, remove, mode=None):
    locations = targets(Path.home())
    profile = (ROOT / "AGENTS.md").read_bytes().rstrip() + b"\n"
    skills = {}
    for source in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name = source.parent.name
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            raise ValueError(f"invalid skill directory: {name}")
        skills[name] = source.read_bytes().rstrip() + b"\n"
    if not skills or not profile.strip():
        raise ValueError("missing source instructions or skills")
    changes = []
    seen = set()
    for client in clients:
        instructions, folder = locations[client]
        override = instructions.with_name("AGENTS.override.md")
        if client == "codex" and override.is_file() and override.stat().st_size:
            print(f"Warning: {override} may shadow the Codex profile.", file=sys.stderr)
        entries = [(instructions, profile, profile_update)]
        entries.extend((folder / name / "SKILL.md", body, skill_update)
                       for name, body in skills.items())
        for path, body, update in entries:
            try:
                if update is skill_update and path.parent.is_symlink():
                    raise ValueError("skill directory is a symbolic link")
                canonical = path.resolve()
                if canonical in seen or canonical == ROOT or ROOT in canonical.parents:
                    raise ValueError("conflicting destination or source checkout")
                seen.add(canonical)
                old = read(path)
                if (update is skill_update and not remove and old is None
                        and path.parent.is_dir() and any(path.parent.iterdir())):
                    raise ValueError("existing nonempty skill directory")
                if update is profile_update:
                    new = profile_update(old, body, remove, mode)
                else:
                    new = skill_update(old, body, remove)
                if new != old:
                    changes.append((path, old, new, update is skill_update))
            except ValueError as error:
                raise ValueError(f"{path}: {error}") from error
    return changes


def apply(path, old, new, skill):
    if read(path) != old:
        raise ValueError(f"{path} changed during install, rerun the preview")
    if new is None:
        path.unlink()
        if skill and not any(path.parent.iterdir()):
            path.parent.rmdir()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(new)
        except BaseException:
            stream.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        if old is not None:
            temp.chmod(stat.S_IMODE(path.stat().st_mode))
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clients", nargs="+", choices=(*CLIENTS, "all"))
    parser.add_argument("--apply", action="store_true", help="write the previewed changes")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--remove", action="store_true", help="remove managed files and blocks")
    action.add_argument("--mode", choices=MODE_SUFFIX, help="client preference, ask if genuinely unsure")
    args = parser.parse_args()
    clients = CLIENTS if "all" in args.clients else list(dict.fromkeys(args.clients))
    try:
        changes = plan(clients, args.remove, args.mode)
        for path, old, new, _ in changes:
            action = "remove" if new is None else "create" if old is None else "update"
            print(f"{action:6} {path}")
        if not changes:
            print("No changes.")
        elif args.apply:
            for change in changes:
                apply(*change)
            print(f"Changed {len(changes)} files. Start a fresh session.")
        else:
            print(f"Preview only: {len(changes)} files. Add --apply to write.")
    except (OSError, ValueError) as error:
        print(f"Stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
