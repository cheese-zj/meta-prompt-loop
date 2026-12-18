"""Check the portable skill and run the offline prompt renderer as a user would."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "meta-prompt-loop"
REFERENCES = SKILL / "references"
STYLES = {p.stem: p for p in (REFERENCES / "styles").glob("*.md")}


def contents(path):
    return path.read_text(encoding="utf-8")


class SkillTests(unittest.TestCase):
    def test_portable_references(self):
        entry = contents(SKILL / "SKILL.md")
        links = re.findall(r"\]\(([^)]+)\)", entry)
        targets = {SKILL / link for link in links}
        self.assertEqual(targets, set(REFERENCES.rglob("*.md")))
        for target in targets:
            self.assertIn(SKILL, target.resolve().parents)
            self.assertTrue(contents(target).strip(), target)

    def test_entry_size(self):
        entry = SKILL / "SKILL.md"
        self.assertLessEqual(len(contents(entry).splitlines()), 90)
        self.assertLessEqual(entry.stat().st_size, 6144)

    def test_documentation_links(self):
        for source in [
            *ROOT.glob("README*.md"),
            ROOT / "evals" / "README.md",
            *SKILL.rglob("*.md"),
        ]:
            for link in re.findall(r"\]\(([^)]+)\)", contents(source)):
                if "://" not in link:
                    self.assertTrue((source.parent / link.split("#")[0]).exists(), link)


class RendererTests(unittest.TestCase):
    def render(self, *args, stdin=""):
        with tempfile.TemporaryDirectory() as empty:
            result = subprocess.run(
                [sys.executable, "-B", str(ROOT / "prompt.py"), *args],
                input=stdin,
                capture_output=True,
                encoding="utf-8",
                cwd=empty,
            )
            self.assertEqual(list(Path(empty).iterdir()), [])
            return result

    def test_discovery(self):
        result = self.render("--list")
        self.assertEqual(result.returncode, 0, result.stderr)
        listed = [line.split()[0] for line in result.stdout.splitlines()]
        self.assertCountEqual(listed, STYLES.keys())
        self.assertTrue({"swarm", "zerg"}.issubset(listed))

    def test_each_style_in_isolation(self):
        task = "给定 007 和 7，保留原值。\n$(echo do-not-expand) `literal`"
        for name, path in STYLES.items():
            with self.subTest(style=name):
                result = self.render(name, task)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(result.stdout.endswith(task + "\n"))
                self.assertEqual(result.stdout.count(task), 1)
                self.assertIn(contents(REFERENCES / "loop.md").strip(), result.stdout)
                self.assertIn(contents(path).strip(), result.stdout)
                for other in STYLES.values():
                    if other != path:
                        self.assertNotIn(contents(other).strip(), result.stdout)

    def test_brief_and_stdin(self):
        task = "Only consider A.\nKeep B unchanged."
        brief = self.render("--brief", "patch", "-", stdin=task)
        self.assertEqual(brief.returncode, 0, brief.stderr)
        self.assertEqual(brief.stdout, self.render("--brief", "patch", task).stdout)
        self.assertNotEqual(brief.stdout, self.render("patch", task).stdout)
        self.assertTrue(brief.stdout.endswith(task + "\n"))

    def test_invalid_input_produces_no_prompt(self):
        for args in [
            (),
            ("zerg",),
            ("swarm", "  "),
            ("build", "-"),
            ("../loop", "x"),
            ("--list", "patch"),
        ]:
            with self.subTest(args=args):
                result = self.render(*args)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
