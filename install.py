"""Install portable instructions and skills into selected local clients. Preview by default."""

import argparse
import hashlib
import json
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


def read(path):
    if path.is_symlink():
        raise ValueError("will not replace a symbolic link")
    if not path.exists():
        return None
    if not path.is_file() or path.stat().st_nlink != 1:
        raise ValueError("expected a regular, unshared file")
    return path.read_bytes()


INVENTORY = ".more-effective-agentic-work.json"
RESOURCE_DIRS = {"assets", "references", "scripts", "templates", "examples"}
SKILL_NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def validate_key(key):
    """Restrict inventory paths to portable, relative files below a skill."""
    parts = key.split("/")
    if (not SKILL_NAME.fullmatch(parts[0]) or len(parts[0]) > 64
            or not (parts[1:] == ["SKILL.md"] or
                    (len(parts) >= 3 and parts[1] in RESOURCE_DIRS))
            or any(not re.fullmatch(r"[a-zA-Z0-9_-][a-zA-Z0-9._-]*", part)
                   or part.endswith(".") for part in parts[1:])
            or any(re.fullmatch(r"(con|prn|aux|nul|com[1-9]|lpt[1-9])", part.split(".")[0], re.I)
                   for part in parts)):
        raise ValueError(f"invalid skill path: {key}")


def collect_sources():
    root = ROOT / "skills"
    files = {}
    if root.is_symlink():
        raise ValueError("linked skills source")
    for folder in sorted(root.iterdir()):
        if folder.name.startswith(".") or folder.name == "__pycache__":
            continue
        if folder.is_symlink() or not folder.is_dir():
            raise ValueError(f"invalid skill directory: {folder}")
        entry = folder / "SKILL.md"
        if not entry.is_file():
            raise ValueError(f"missing {entry}")
        for path in sorted(folder.rglob("*")):
            relative = path.relative_to(folder)
            if "__pycache__" in relative.parts or path.name == ".DS_Store":
                continue
            if path.is_symlink():
                raise ValueError(f"linked source: {path}")
            if path.is_dir():
                if relative.parts[0] not in RESOURCE_DIRS:
                    raise ValueError(f"unexpected skill directory: {path}")
                continue
            key = path.relative_to(root).as_posix()
            validate_key(key)
            body = read(path)
            if path == entry:
                body = body.rstrip() + b"\n"
                body += FOOTER + digest(body) + b" -->\n"
            files[key] = body
    if not files or len({k.casefold() for k in files}) != len(files):
        raise ValueError("missing skills or case-insensitive name collision")
    return files


def inventory_bytes(hashes):
    payload = json.dumps(hashes, sort_keys=True, indent=2).encode("ascii")
    return (b'{"version": 1, "sha256": "' + digest(payload)
            + b'", "files": ' + payload + b'}\n')


def load_inventory(data):
    try:
        hashes = json.loads(data.decode("ascii"))["files"]
        if not isinstance(hashes, dict) or inventory_bytes(hashes) != data:
            raise ValueError
        for key, signature in hashes.items():
            validate_key(key)
            if not re.fullmatch(r"[0-9a-f]{64}", signature):
                raise ValueError
            if key.split("/")[0] + "/SKILL.md" not in hashes:
                raise ValueError
    except (ValueError, TypeError, KeyError) as exc:
        raise ValueError("damaged or unrecognized skill inventory") from exc
    return hashes


def legacy_inventory(folder):
    """Recognize old installs by their checksummed entry points, even after a rename."""
    hashes = {}
    if folder.is_dir():
        for parent in folder.iterdir():
            if parent.is_symlink() or not SKILL_NAME.fullmatch(parent.name):
                continue
            entry = parent / "SKILL.md"
            if entry.is_symlink() or not entry.is_file():
                continue
            content = entry.read_bytes()
            body, marker, tail = content.rpartition(FOOTER)
            if marker:
                if tail != digest(body) + b" -->\n":
                    raise ValueError(f"locally edited legacy skill: {entry}")
                hashes[parent.name + "/SKILL.md"] = digest(content).decode()
    return hashes


def check_parents(path, folder):
    if folder is None:
        return
    for parent in path.parents:
        if parent.is_symlink():
            raise ValueError(f"skill directory is a symbolic link: {parent}")
        if parent.exists() and not parent.is_dir():
            raise ValueError(f"expected a directory: {parent}")
        if parent == folder:
            return
    raise ValueError(f"destination outside skills directory: {path}")


def plan(clients, remove, mode=None):
    locations = targets(Path.home())
    profile = b"" if remove else (ROOT / "AGENTS.md").read_bytes().rstrip() + b"\n"
    if not remove and not profile.strip():
        raise ValueError("missing source instructions")
    sources = {} if remove else collect_sources()
    desired = {key: digest(body).decode() for key, body in sources.items()}
    changes = []
    seen = set()

    def inspect(path, folder=None):
        check_parents(path, folder)
        canonical = path.resolve()
        if canonical in seen or canonical == ROOT or ROOT in canonical.parents:
            raise ValueError(f"conflicting destination or source checkout: {path}")
        seen.add(canonical)
        return read(path)

    for client in clients:
        instructions, folder = locations[client]
        override = instructions.with_name("AGENTS.override.md")
        if client == "codex" and override.is_file() and override.stat().st_size:
            print(f"Warning: {override} may shadow the Codex profile.", file=sys.stderr)
        old = inspect(instructions)
        try:
            new = profile_update(old, profile, remove, mode)
        except ValueError as error:
            raise ValueError(f"{instructions}: {error}") from error
        if old != new:
            changes.append((instructions, old, new, None))

        manifest = folder / INVENTORY
        data = inspect(manifest, folder)
        managed = legacy_inventory(folder) if data is None else load_inventory(data)
        keys = set(managed) | set(desired)
        if len({key.casefold() for key in keys}) != len(keys):
            raise ValueError("case-only rename, remove the previous install first")
        for key in sorted(keys):
            path = folder / key
            old = inspect(path, folder)
            new = sources.get(key)
            if key not in managed:
                if old is not None:
                    raise ValueError(f"{path} belongs to another source")
                if (key.count("/") == 1 and path.parent.is_dir()
                        and any(path.parent.iterdir())):
                    raise ValueError(f"existing nonempty skill directory: {path.parent}")
            elif old is not None and digest(old).decode() != managed[key] and old != new:
                raise ValueError(f"managed skill has local edits: {path}")
            if old != new:
                changes.append((path, old, new, folder))
        updated = None if remove else inventory_bytes(desired)
        if data != updated:
            changes.append((manifest, data, updated, folder))
    return changes


def apply(path, old, new, folder):
    check_parents(path, folder)
    if read(path) != old:
        raise ValueError(f"{path} changed during install, rerun the preview")
    if new is None:
        path.unlink()
        if folder is not None:
            parent = path.parent
            while parent != folder and not any(parent.iterdir()):
                parent.rmdir()
                parent = parent.parent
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
