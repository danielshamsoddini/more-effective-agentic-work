# Local installation

The installer copies a single shared profile and the skill folders and their bundled resources to the selected clients. It runs locally, makes no network requests and changes no project checkout or account settings. Review the source and the preview before applying it. It does not install the clients themselves.

| Local client | Profile | Skills |
| --- | --- | --- |
| [Codex guidance](https://developers.openai.com/codex/guides/agents-md) · [skills](https://developers.openai.com/codex/skills) | `~/.codex/AGENTS.md` | `~/.agents/skills/` |
| [Claude Code guidance](https://code.claude.com/docs/en/memory) · [skills](https://code.claude.com/docs/en/skills) | `~/.claude/CLAUDE.md` | `~/.claude/skills/` |
| [Antigravity rules](https://antigravity.google/docs/rules/) · [skills](https://antigravity.google/docs/skills/) | `~/.gemini/AGENTS.md` | `~/.gemini/config/skills/` |

The script honors `CODEX_HOME` for Codex instructions and `CLAUDE_CONFIG_DIR` for Claude Code. Codex's personal skills still go under `~/.agents/skills`. Other tools that read shared skills or Gemini rules may also discover these files. Check the paths in the preview.

## Mode defaults

Both modes and all workflows install together. The mode is an instruction to the agent, not a model switch or a permissions setting. No background process or network connection is needed to switch.

- In chat, say “startup mode” or “research mode” for the current task and its follow-ups. Say “auto mode” to clear that choice. Start an unrelated topic normally.
- In the target project's instructions, optionally state a default for that project. For example, “Use startup mode here. Prioritize first revenue and low maintenance.” An explicit request takes precedence.
- Optionally set a preference by client. Omit the flag on routine updates to preserve each client's current preference. New installations default to auto.
- If genuinely unsure which mode to use, ask the user and wait before doing mode-specific work. This applies even with a project or client preference. An explicit choice, a clear goal or a request for both needs no confirmation.

```sh
python3 install.py codex --mode research --apply
python3 install.py claude antigravity --mode startup --apply
python3 install.py all --mode auto --apply
```

These are independent examples. The last command clears all installed preferences for mode selection. Remove `--apply` for a preview. To test both lenses in one session, use [the same idea twice](modes.md).

## Behavior

- `python3 install.py codex claude` lists changes without writing. Add `--apply` to install. Rerunning updates the managed copies. Profile installation uses the actual text of the shared AGENTS.md so the destination does not depend on imports into this checkout.
- Existing profile content is preserved. A marked block with a checksum is appended. The installer refuses locally edited blocks, foreign skill files, linked skill directories and linked destination files. It checks all selected destinations before writing. File replacement is atomic per file. A system error partway through can still leave a partial installation. Fix the cause and preview again. If the interrupted run left new files outside the inventory, inspect and back them up before moving them aside and retrying.
- For a conflict, compare the two files. Move your existing skill to a distinct name or deliberately merge its useful changes into the source before reinstalling. Preserve a backup before resolving any local changes. The installer does not decide which instructions should win.
- `python3 install.py codex --remove --apply` removes the managed profile block and unmodified installed skills for Codex. This also covers earlier managed names and resources absent from the checkout. Unrelated files are preserved. Empty parent directories can remain.
- Install a single skill manually by copying just its folder to the client's skills location if it is absent there. Manual copies remain yours to manage. Keep the automatic installer and manual copies separate.

## Updating and retiring skills

Each skills directory has a `.more-effective-agentic-work.json` inventory of managed relative paths and SHA-256 hashes. It contains no prompts, results or project state. On the first upgrade from an older install, the installer recognizes its previous checksummed skill footers. Use the same checkout to preview and apply an update.

```sh
git pull --ff-only
python3 install.py all
python3 install.py all --apply
```

Review `remove` lines as carefully as additions. A rename appears as retiring the old files and installing the new ones. Only unmodified managed files are retired. A conflict or damaged inventory stops the preview before any client is changed. Keep the inventory with its installation. Restore a damaged one from a known good backup before trying again. For a case-only rename, remove the managed installation first, then reinstall with the intended mode preference.

### Bundled files

Put optional resources under `assets/`, `references/`, `scripts/`, `examples/` or `templates/` inside a skill and link them from its entry point. Use portable filenames with letters, digits, underscores, hyphens and internal dots. Avoid linked files, hidden files and reserved device names. A resource is copied byte for byte. The installer never runs scripts or marks them executable. Document the interpreter to use and review a script before running it. Keep personal data out of these folders.

## Verify in a fresh session

Open an unrelated project. Ask the agent to report the source paths for personal guidance and the skill named `paper-to-code`, then describe its smallest numerical check. Confirm the paths match the table. Use [behavior probes](../tests/behavior.md) to check application.

If discovery fails, check the environment where the agent actually runs, profile overrides, managed policies and the client's version. A nonempty global `AGENTS.override.md` can shadow Codex's normal profile. A remote worker, container, browser conversation or another OS account may have a different home directory. An install on a laptop does not populate a remote machine.

The portable fallback is to supply the [profile](../AGENTS.md) and one relevant skill directly in the session. For a project with its own instructions, keep those constraints in the project. Avoid pasting the entire skill collection into every prompt.
