"""Tests for harness.py. Run them with: python3 -m unittest discover harness/tests"""

import contextlib
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import harness  # noqa: E402

EXAMPLE = (harness.HARNESS / "profile.example.toml").read_text(encoding="utf-8")
DOCUMENTATION = (harness.HARNESS / "profile.documentation.toml").read_text(encoding="utf-8")


class HarnessTest(unittest.TestCase):
    def setUp(self):
        self.project = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.project)
        (self.project / ".ai").mkdir()
        self.write_profile(EXAMPLE)

    def write_profile(self, text):
        (self.project / harness.PROFILE).write_text(text, encoding="utf-8")

    def run_harness(self, *arguments):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = harness.main([arguments[0], str(self.project), *arguments[1:]])
        return code, output.getvalue()

    def assert_refused(self, message, *arguments):
        code, output = self.run_harness(*arguments)
        self.assertEqual(code, 1, output)
        self.assertIn(message, output)

    def assert_works(self, *arguments):
        code, output = self.run_harness(*arguments)
        self.assertEqual(code, 0, output)

    def file(self, name):
        return self.project / name

    def test_apply_writes_a_project_that_passes_check(self):
        self.assert_refused("missing: .claude/agents/builder.md", "check")
        self.assert_works("apply")
        self.assert_works("check")
        self.assert_works("apply")
        architect = self.file(".claude/agents/architect.md").read_text()
        self.assertIn("Agent(builder, reviewer)", architect)
        self.assertIn('model: "opus"', architect)
        self.assertIn("  - run-flow\n", architect)
        builder = self.file(".claude/agents/builder.md").read_text()
        self.assertNotIn("Agent(", builder)
        self.assertTrue(self.file(".claude/skills/commit-task/SKILL.md").is_file())

    def test_only_the_skills_of_the_chosen_roles_are_written(self):
        self.assert_works("apply")
        self.assertFalse(self.file(".claude/agents/writer.md").exists())
        self.assertFalse(self.file(".claude/skills/content-batch").exists())
        self.write_profile(DOCUMENTATION)
        self.assert_works("apply")
        self.assert_works("check")
        contributor = self.file(".claude/agents/contributor.md").read_text()
        self.assertIn("Agent(reviewer)", contributor)
        architect = self.file(".claude/agents/architect.md").read_text()
        self.assertIn("Agent(builder, writer, reviewer)", architect)
        self.assertTrue(self.file(".claude/skills/review-change/content.md").is_file())
        self.write_profile(EXAMPLE)
        self.assert_works("apply")
        self.assertFalse(self.file(".claude/skills/content-batch").exists())

    def test_the_contributor_needs_its_settings(self):
        self.write_profile(DOCUMENTATION.replace('content = ["docs/**"]', ""))
        self.assert_refused("contributor needs paths.content", "apply")
        self.write_profile(DOCUMENTATION.replace('content_branch = "content/{name}"', ""))
        self.assert_refused("contributor needs git.content_branch", "apply")

    def test_a_model_can_be_changed(self):
        self.write_profile(EXAMPLE.replace('# builder = "opus"', 'builder = "haiku"'))
        self.assert_works("apply")
        self.assertIn('model: "haiku"', self.file(".claude/agents/builder.md").read_text())

    def test_project_skills_must_exist_and_are_kept(self):
        self.write_profile(EXAMPLE.replace("project_skills = []", 'project_skills = ["api-rules"]'))
        self.assert_refused("api-rules/SKILL.md does not exist", "apply")
        skill = self.file(".claude/skills/api-rules/SKILL.md")
        skill.parent.mkdir(parents=True)
        skill.write_text("mine")
        self.assert_works("apply")
        self.assertIn("`api-rules`", self.file(".claude/agents/reviewer.md").read_text())
        self.assertEqual(skill.read_text(), "mine")

    def test_subject_skills_are_chosen_in_the_profile(self):
        self.write_profile(EXAMPLE.replace("\nskills = []", '\nskills = ["draw-diagrams", "write-myst"]'))
        self.assert_works("apply")
        self.assertIn("`draw-diagrams`, `write-myst`", self.file(".claude/agents/builder.md").read_text())
        self.assertTrue(self.file(".claude/skills/write-myst/convert.md").is_file())
        self.assertFalse(self.file(".claude/skills/link-pages").exists())
        self.write_profile(EXAMPLE.replace("\nskills = []", '\nskills = ["no-such-skill"]'))
        self.assert_refused("the skill no-such-skill does not exist", "apply")
        self.write_profile(EXAMPLE.replace("\nskills = []", '\nskills = ["plan-task"]'))
        self.assert_refused("plan-task already comes with its role", "apply")
        self.write_profile(EXAMPLE)
        self.assert_works("apply")
        self.assertFalse(self.file(".claude/skills/draw-diagrams").exists())

    def test_files_of_the_project_are_never_replaced(self):
        agent = self.file(".claude/agents/builder.md")
        agent.parent.mkdir(parents=True)
        agent.write_text("mine")
        self.assert_refused("not written by the harness", "apply", "--force")
        self.assertEqual(agent.read_text(), "mine")
        self.assertFalse(self.file(".claude/agents/architect.md").exists())

    def test_changes_by_hand_need_force(self):
        self.assert_works("apply")
        agent = self.file(".claude/agents/builder.md")
        agent.write_text("changed")
        self.assert_refused("changed by hand: .claude/agents/builder.md", "check")
        self.assert_refused("changed by hand", "apply")
        self.assertEqual(agent.read_text(), "changed")
        self.assert_works("apply", "--force")
        self.assert_works("check")

    def test_files_no_longer_needed_are_removed(self):
        self.assert_works("apply")
        old = self.file(".claude/skills/old-skill/SKILL.md")
        old.parent.mkdir()
        old.write_text("old")
        lock = json.loads(self.file(harness.LOCK).read_text())
        lock["files"][".claude/skills/old-skill/SKILL.md"] = harness.digest(b"old")
        self.file(harness.LOCK).write_text(json.dumps(lock))
        self.assert_refused("no longer needed", "check")
        self.assert_works("apply")
        self.assertFalse(old.parent.exists())

    def test_the_lock_cannot_name_files_elsewhere(self):
        for name in ("src/app.py", ".claude/skills/../../src/app.py"):
            self.file(harness.LOCK).write_text(json.dumps({"files": {name: "x"}}))
            self.assert_refused("outside the harness folders", "apply")
        self.file(harness.LOCK).write_text("[]")
        self.assert_refused("damaged", "apply")

    def test_symbolic_links_are_refused(self):
        with tempfile.TemporaryDirectory() as elsewhere:
            self.file(".claude").symlink_to(elsewhere)
            self.assert_refused("symbolic link", "apply")
            self.assertEqual(list(Path(elsewhere).iterdir()), [])

    def test_mistakes_in_the_profile_are_reported(self):
        cases = {
            'tasks = "each"': ('tasks = "never"', "approval.tasks must be"),
            'project = "example-shop"': ("", "project is missing"),
            "[approval]": ("[aproval]", "aproval is not a setting"),
            '"architect", "builder", "reviewer"': ('"architect", "builder"', "role reviewer is required"),
            '"reviewer"]': ('"reviewer", "pilot"]', "there is no role pilot"),
            '# builder = "opus"': ('pilot = "opus"', "models.pilot is not one of"),
            'quick = "npm test"': ("quick = 3", "checks.quick must be a text"),
            "[git]": ("[git", "not valid TOML"),
            'mode = "task"': ('mode = "fast"', "mode must be"),
            'branch = "work/{name}"': ('branch = "work/{slug}"', "git.branch must be a text with no other"),
        }
        for old, (new, message) in cases.items():
            with self.subTest(message):
                self.assertIn(old, EXAMPLE)
                self.write_profile(EXAMPLE.replace(old, new))
                self.assert_refused(message, "apply")
        self.file(harness.PROFILE).unlink()
        self.assert_refused("does not exist", "apply")


class ContentTest(unittest.TestCase):
    def test_roles_and_skills_fit_together(self):
        used = set()
        for path in (harness.HARNESS / "roles").glob("*.toml"):
            role = harness.read_toml(path)
            self.assertEqual(role["name"], path.stem)
            self.assertLessEqual(len(role["skills"]), harness.MAX_PRELOADED)
            used.update(role["skills"], role.get("on_demand", []))
            for name in role.get("on_demand", []):
                texts = [role["instructions"]] + [
                    (harness.HARNESS / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
                    for skill in role["skills"]
                ]
                self.assertTrue(any(f"`{name}`" in text for text in texts), f"{path.stem}: {name}")
        skills = {path.name for path in (harness.HARNESS / "skills").iterdir()}
        self.assertLessEqual(used, skills)
        for name in skills - used:
            self.assertIn(f'"{name}"', DOCUMENTATION, "no role or profile names this skill")
        for name in skills:
            text = (harness.HARNESS / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            header = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
            self.assertIsNotNone(header, name)
            self.assertEqual(header[1], name)
            self.assertNotIn(": ", header[2], "a colon would break the YAML")


if __name__ == "__main__":
    unittest.main()
