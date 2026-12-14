"""Validate this repo's deliberately simple portable skill format with stdlib."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ContentTest(unittest.TestCase):
    def test_profile(self):
        self.assertEqual((ROOT / "CLAUDE.md").read_text().strip(), "@AGENTS.md")
        self.assertLess((ROOT / "AGENTS.md").stat().st_size, 6000)
        self.assertLessEqual(len((ROOT / "docs/chat-instructions.md").read_text(encoding="utf-8")), 1500)

    def test_skill_index_and_frontmatter(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        folders = [d for d in (ROOT / "skills").iterdir() if d.is_dir()]
        self.assertTrue(folders)
        for folder in folders:
            with self.subTest(skill=folder.name):
                self.assertRegex(folder.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLessEqual(len(folder.name), 64)
                self.assertTrue((folder / "SKILL.md").is_file())
                for resource in folder.iterdir():
                    if resource.name != "SKILL.md":
                        self.assertTrue(resource.is_dir())
                        self.assertIn(resource.name, {"scripts", "references", "assets", "templates", "examples"})
                source = (folder / "SKILL.md").read_text(encoding="utf-8")
                lines = source.splitlines()
                self.assertEqual(lines[:2], ["---", "name: " + folder.name])
                self.assertRegex(lines[2], r"^description: \S.{10,1023}$")
                self.assertNotIn(": ", lines[2][13:])
                self.assertNotIn(" #", lines[2])
                self.assertEqual(lines[3], "---")
                self.assertTrue(lines[5].startswith("# "))
                self.assertEqual(readme.count(f"(skills/{folder.name}/SKILL.md)"), 1)

    def test_internal_links(self):
        for parent in (ROOT, ROOT / "docs", ROOT / "tests", ROOT / "templates", ROOT / "evals",
                       *(ROOT / "skills").iterdir()):
            for path in parent.glob("*.md"):
                body = path.read_text(encoding="utf-8")
                for target in re.findall(r"\]\(([^ )]+)\)", body):
                    if target.startswith(("https://", "#")):
                        continue
                    dest = (path.parent / target.split("#")[0]).resolve()
                    self.assertIn(ROOT, dest.parents)
                    self.assertTrue(dest.is_file(), f"{path.name}: {target}")

    def test_both_modes_are_discoverable(self):
        profile = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for mode in ("startup-mode", "research-mode"):
            self.assertIn(mode, profile)
            self.assertTrue((ROOT / "skills" / mode / "SKILL.md").is_file())
        startup = (ROOT / "skills/startup-mode/SKILL.md").read_text(encoding="utf-8")
        for name in ("opportunity-scout", "demand-test", "product-economics", "ship-mvp"):
            self.assertIn(name, startup)
            self.assertTrue((ROOT / "skills" / name / "SKILL.md").is_file())

    def test_workflows_and_bundled_resources(self):
        skills = ROOT / "skills"
        prompts = (ROOT / "docs/prompts.md").read_text(encoding="utf-8")
        for name in ("research-ideation", "project-onboarding", "systematic-debugging",
                     "product-taste", "long-horizon-execution"):
            self.assertIn(name, prompts)
            self.assertTrue((skills / name / "SKILL.md").is_file())
        for mode, linked in (("research-mode", "research-ideation"),
                             ("startup-mode", "product-taste")):
            self.assertIn(linked, (skills / mode / "SKILL.md").read_text(encoding="utf-8"))
        for path in skills.glob("*/assets/*.md"):
            self.assertIn(f"(assets/{path.name})",
                          (path.parents[1] / "SKILL.md").read_text(encoding="utf-8"))

    def test_ask_when_mode_unclear(self):
        for name in ("AGENTS.md", "docs/chat-instructions.md"):
            profile = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("unsure which mode to use, ask me before choosing", profile)
