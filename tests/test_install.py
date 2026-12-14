"""Offline checks against disposable profiles only."""

import hashlib
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstallTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / "empty home"
        self.home.mkdir()
        self.source = self.root / "source"
        shutil.copytree(ROOT / "skills", self.source / "skills")
        for name in ("AGENTS.md", "install.py"):
            shutil.copy(ROOT / name, self.source / name)
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        for key in ("CODEX_HOME", "CLAUDE_CONFIG_DIR"):
            self.env.pop(key, None)

    def cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, str(self.source / "install.py"), *args],
            env=self.env, capture_output=True, text=True, cwd=self.root,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result.stdout + result.stderr

    def test_preview_install_idempotence_and_removal(self):
        self.assertIn("Preview only", self.cli("all"))
        self.assertFalse(list(self.home.iterdir()))
        self.cli("all", "--apply")
        profile = (ROOT / "AGENTS.md").read_bytes()
        for name in (".codex/AGENTS.md", ".claude/CLAUDE.md", ".gemini/AGENTS.md"):
            self.assertIn(profile, (self.home / name).read_bytes())
        for place in (".agents/skills", ".claude/skills", ".gemini/config/skills"):
            for skill in (ROOT / "skills").glob("*/SKILL.md"):
                dest = self.home / place / skill.parent.name / "SKILL.md"
                self.assertTrue(dest.read_bytes().startswith(skill.read_bytes()))
        self.assertIn("No changes", self.cli("all", "--apply"))
        self.cli("all", "--apply", "--remove")
        self.assertFalse([f for f in self.home.rglob("*") if f.is_file()])
        self.assertIn("No changes", self.cli("all", "--remove"))

    def test_user_instructions_and_updated_sources(self):
        dest = self.home / ".claude/CLAUDE.md"
        dest.parent.mkdir()
        original = b"# My instructions\r\nKeep this."
        dest.write_bytes(original)
        self.cli("claude", "--apply")
        self.assertTrue(dest.read_bytes().startswith(original))
        extra = b"\nMore user guidance."
        dest.write_bytes(dest.read_bytes() + extra)
        (self.source / "AGENTS.md").write_text("Revised guidance\n")
        skill = self.source / "skills/research-brief/SKILL.md"
        skill.write_bytes(skill.read_bytes() + b"\nAnother check.\n")
        self.cli("claude", "--apply")
        self.assertIn(b"Revised guidance", dest.read_bytes())
        self.assertIn(b"Another check.", (dest.parent / "skills/research-brief/SKILL.md").read_bytes())
        self.cli("claude", "--remove", "--apply")
        self.assertEqual(dest.read_bytes(), original + extra)
        self.assertFalse((self.home / ".codex").exists())

    def test_conflict_blocks_entire_plan(self):
        target = self.home / ".gemini/config/skills/study-excellence/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_text("independent skill")
        self.assertIn("another source", self.cli("all", "--apply", success=False))
        self.assertFalse((self.home / ".codex").exists())
        self.assertEqual(target.read_text(), "independent skill")

    def test_modified_managed_profile_is_preserved(self):
        self.cli("codex", "--apply")
        path = self.home / ".codex/AGENTS.md"
        modified = path.read_bytes().replace(b"How I work", b"Local edit")
        path.write_bytes(modified)
        self.assertIn("changed", self.cli("codex", "--apply", "--remove", success=False))
        self.assertEqual(path.read_bytes(), modified)

    def test_modified_skill_is_preserved(self):
        self.cli("claude", "--apply")
        skill = self.home / ".claude/skills/session-handoff/SKILL.md"
        skill.write_bytes(skill.read_bytes() + b"local edit")
        self.cli("claude", "--remove", "--apply", success=False)
        self.assertTrue(skill.read_bytes().endswith(b"local edit"))

    def test_custom_paths_and_codex_override(self):
        self.env["CODEX_HOME"] = str(self.home / "custom")
        self.env["CLAUDE_CONFIG_DIR"] = str(self.home / "other")
        folder = self.home / "custom"
        folder.mkdir()
        (folder / "AGENTS.override.md").write_text("override")
        self.assertIn("shadow", self.cli("codex", "claude", "--apply"))
        self.assertTrue((folder / "AGENTS.md").is_file())
        self.assertTrue((self.home / ".agents/skills/design-review/SKILL.md").is_file())
        self.assertTrue((self.home / "other/CLAUDE.md").is_file())
        self.assertTrue((self.home / "other/skills/design-review/SKILL.md").is_file())

    def test_mode_preference_is_per_client_and_survives_updates(self):
        self.cli("codex", "--mode", "research", "--apply")
        self.cli("claude", "--mode", "startup", "--apply")
        self.cli("all", "--apply")
        profile = self.source / "AGENTS.md"
        profile.write_bytes(profile.read_bytes() + b"\nUpdate shared guidance.\n")
        self.cli("all", "--apply")
        for relative, choice in ((".codex/AGENTS.md", "research"),
                                 (".claude/CLAUDE.md", "startup"),
                                 (".gemini/AGENTS.md", None)):
            content = (self.home / relative).read_text(encoding="utf-8")
            self.assertIn("Update shared guidance.", content)
            self.assertIn("startup-mode", content)
            self.assertIn("research-mode", content)
            if choice:
                self.assertEqual(content.count("## Local default"), 1)
                self.assertIn(f"prefer {choice} mode.", content)
                self.assertIn("ask me before choosing", content.split("## Local default")[1])
            else:
                self.assertNotIn("## Local default", content)
        self.assertIn("No changes", self.cli("all", "--apply"))

    def test_legacy_preferences_upgrade_without_silent_mode_selection(self):
        for name, mode in ((".codex/AGENTS.md", "startup"), (".claude/CLAUDE.md", "research")):
            dest = self.home / name
            dest.parent.mkdir()
            previous = (f"# Old profile\n\n## Local default\n\n"
                        f"For ambiguous research or startup work, prefer {mode} mode.\n").encode()
            signature = hashlib.sha256(previous).hexdigest().encode()
            dest.write_bytes(b"<!-- more-effective-agentic-work:begin new " + signature
                             + b" -->\n" + previous + b"<!-- more-effective-agentic-work:end -->\n")
        self.cli("codex", "claude", "--apply")
        for name, mode in ((".codex/AGENTS.md", "startup"), (".claude/CLAUDE.md", "research")):
            content = (self.home / name).read_text(encoding="utf-8")
            self.assertIn(f"prefer {mode} mode.", content)
            self.assertNotIn("For ambiguous research or startup work", content)
            self.assertIn("ask me before choosing", content.split("## Local default")[1])
        self.assertIn("No changes", self.cli("codex", "claude"))

    def test_mode_switch_preview_reset_and_remove(self):
        profile = self.home / ".codex/AGENTS.md"
        profile.parent.mkdir()
        profile.write_bytes(b"existing")
        self.cli("codex", "--mode", "startup")
        self.assertEqual(profile.read_bytes(), b"existing")
        for choice in ("startup", "research", "auto"):
            self.cli("codex", "--mode", choice, "--apply")
            data = profile.read_bytes()
            self.assertEqual(data.count(b"## Local default"), int(choice != "auto"))
            if choice != "auto":
                self.assertIn(f"prefer {choice} mode.".encode(), data)
        self.cli("codex", "--remove", "--apply")
        self.assertEqual(profile.read_bytes(), b"existing")

    def test_refuse_linked_skill(self):
        dest = self.home / ".agents/skills"
        dest.mkdir(parents=True)
        try:
            (dest / "design-review").symlink_to(self.root, target_is_directory=True)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.assertIn("symbolic link", self.cli("codex", "--apply", success=False))
        self.assertFalse((self.root / "SKILL.md").exists())

    def test_retire_and_rename_across_clients(self):
        self.cli("all", "--apply")
        locations = [self.home / part for part in
                     (".agents/skills", ".claude/skills", ".gemini/config/skills")]
        source = self.source / "skills"
        shutil.rmtree(source / "project-onboarding")
        (source / "research-brief").rename(source / "replacement")
        for folder in locations:
            (folder / "project-onboarding/mine.txt").write_bytes(b"my notes")
        preview = self.cli("all")
        self.assertIn("remove", preview)
        self.assertIn("replacement", preview)
        self.assertTrue(all((p / "research-brief").is_dir() for p in locations))
        self.cli("all", "--apply")
        for folder in locations:
            self.assertFalse((folder / "research-brief").exists())
            self.assertTrue((folder / "replacement/SKILL.md").is_file())
            self.assertFalse((folder / "project-onboarding/assets").exists())
            self.assertEqual([f.name for f in (folder / "project-onboarding").iterdir()],
                             ["mine.txt"])
        self.assertIn("No changes", self.cli("all"))
        shutil.rmtree(source)
        self.cli("all", "--apply", "--remove")
        self.assertEqual(sorted(f.read_bytes() for f in self.home.rglob("*") if f.is_file()),
                         [b"my notes"] * 3)

    def test_migrate_retired_legacy_skill_and_keep_foreign_files(self):
        folder = self.home / ".agents/skills"
        legacy = folder / "old-name/SKILL.md"
        foreign = folder / "unrelated/SKILL.md"
        for path in (legacy, foreign):
            path.parent.mkdir(parents=True)
        body = b"older release\n"
        legacy.write_bytes(body + b"<!-- more-effective-agentic-work:skill "
                           + hashlib.sha256(body).hexdigest().encode() + b" -->\n")
        foreign.write_bytes(b"unrelated")
        self.cli("codex", "--apply")
        self.assertFalse(legacy.exists())
        self.assertTrue((folder / ".more-effective-agentic-work.json").is_file())
        self.cli("codex", "--remove", "--apply")
        self.assertEqual(foreign.read_bytes(), b"unrelated")

    def test_bundles_are_copied_verbatim_and_pruned(self):
        source = self.source / "skills/design-review"
        dest = self.home / ".claude/skills/design-review"
        samples = {"references/table.md": b"Example\r\n",
                   "assets/nested/sample.bin": bytes(range(256)),
                   "examples/tiny.txt": b"one", "templates/record.md": b"two",
                   "scripts/sample.py": b"raise RuntimeError('never execute bundles')"}
        for name, value in samples.items():
            (source / name).parent.mkdir(parents=True)
            (source / name).write_bytes(value)
        self.cli("claude", "--apply")
        for name, value in samples.items():
            self.assertEqual((dest / name).read_bytes(), value)
        (source / "scripts/sample.py").unlink()
        (source / "references/table.md").write_bytes(b"two")
        self.cli("claude", "--apply")
        self.assertFalse((dest / "scripts").exists())
        self.assertEqual((dest / "references/table.md").read_bytes(), b"two")
        self.cli("claude", "--remove", "--apply")
        self.assertFalse(dest.exists())

    def test_edited_retired_asset_prevents_all_writes(self):
        self.cli("all", "--apply")
        target = self.home / ".gemini/config/skills/improve-workflow/assets/correction.md"
        target.write_bytes(b"my changes")
        shutil.rmtree(self.source / "skills/improve-workflow")
        for option in ((), ("--remove",)):
            self.assertIn("local edits", self.cli("all", "--apply", *option, success=False))
            self.assertEqual(target.read_bytes(), b"my changes")
            self.assertTrue((self.home / ".agents/skills/improve-workflow/SKILL.md").exists())

    def test_corrupt_inventory_stops_before_removal(self):
        self.cli("codex", "--apply")
        path = self.home / ".agents/skills/.more-effective-agentic-work.json"
        path.write_bytes(path.read_bytes().replace(b"SKILL.md", b"OTHER.md"))
        self.assertIn("inventory", self.cli("codex", "--remove", "--apply", success=False))
        self.assertTrue((self.home / ".codex/AGENTS.md").exists())

    def test_reject_unsafe_resource_paths_even_with_valid_checksum(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("installer", self.source / "install.py")
        installer = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(installer)
        for key in ("../bad/SKILL.md", "x/assets/../../notes", "x/my.txt",
                    "x/scripts/C:other", "x/assets/.env", "x/assets/a\\b", "/foo/SKILL.md"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                installer.load_inventory(installer.inventory_bytes(
                    {"x/SKILL.md": "a" * 64, key: "b" * 64}))

    def test_refuse_nested_symlink_and_foreign_resource(self):
        self.cli("codex", "--apply")
        folder = self.home / ".agents/skills/design-review"
        asset = self.source / "skills/design-review/assets/notes.txt"
        asset.parent.mkdir()
        asset.write_bytes(b"source")
        target = folder / "assets"
        target.mkdir()
        (target / "notes.txt").write_bytes(b"foreign")
        self.cli("codex", "--apply", success=False)
        self.assertEqual((target / "notes.txt").read_bytes(), b"foreign")
        target.rename(self.root / "outside")
        try:
            target.symlink_to(self.root / "outside", target_is_directory=True)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.assertIn("symbolic link", self.cli("codex", "--apply", success=False))
        self.assertEqual((self.root / "outside/notes.txt").read_bytes(), b"foreign")
