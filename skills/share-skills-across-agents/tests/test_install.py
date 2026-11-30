import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("installer", Path(__file__).resolve().parents[1] / "scripts/install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "checkout with spaces"
        self.skill = self.repo / "sample"
        self.skill.mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("---\nname: sample\ndescription: Example\n---\n")
        self.target = self.root / "agent" / "skills"

    def test_links_are_live_and_idempotent(self):
        self.assertEqual(installer.install(self.repo, [self.target]), 1)
        self.assertTrue((self.target / "sample").is_symlink())
        (self.skill / "SKILL.md").write_text("updated")
        self.assertEqual((self.target / "sample/SKILL.md").read_text(), "updated")
        self.assertEqual(installer.install(self.repo, [self.target]), 0)

    def test_conflict_preserves_files_and_prevents_partial_install(self):
        existing = self.target / "sample"
        existing.mkdir(parents=True)
        (existing / "SKILL.md").write_text("local work")
        earlier = self.root / "other-agent/skills"
        with self.assertRaises(ValueError):
            installer.install(self.repo, [earlier, self.target])
        self.assertFalse(earlier.exists())
        self.assertEqual((existing / "SKILL.md").read_text(), "local work")

    def test_backup_keeps_existing_content_outside_discovery(self):
        existing = self.target / "sample"
        existing.mkdir(parents=True)
        (existing / "SKILL.md").write_text("local work")
        installer.install(self.repo, [self.target], backup=True)
        backups = list((self.target.parent / "skill-backups").glob("sample-*/SKILL.md"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(), "local work")
        self.assertTrue(existing.is_symlink())
        self.assertEqual(list(self.target.iterdir()), [existing])

    def test_dry_run_writes_nothing(self):
        self.assertEqual(installer.install(self.repo, [self.target], dry_run=True), 1)
        self.assertFalse(self.target.exists())

    def test_unknown_skill_writes_nothing(self):
        with self.assertRaises(ValueError):
            installer.install(self.repo, [self.target], names=["missing"])
        self.assertFalse(self.target.exists())

    def test_dangling_symlink_is_preserved(self):
        self.target.mkdir(parents=True)
        destination = self.target / "sample"
        destination.symlink_to(self.root / "missing")
        with self.assertRaises(ValueError):
            installer.install(self.repo, [self.target])
        self.assertEqual(destination.readlink(), self.root / "missing")

    def test_source_cannot_be_replaced(self):
        with self.assertRaises(ValueError):
            installer.install(self.repo, [self.repo], backup=True)
        self.assertTrue((self.skill / "SKILL.md").is_file())

    def run_cli(self, *args):
        scripts = self.repo / "scripts"
        scripts.mkdir(exist_ok=True)
        script = scripts / "install.py"
        script.write_text(Path(installer.__file__).read_text())
        self.home = self.root / "home"
        return subprocess.run([sys.executable, str(script), *args],
                              env={**os.environ, "HOME": str(self.home)},
                              capture_output=True, text=True)

    def test_agy_cli_uses_global_customization_root(self):
        result = self.run_cli("--agent", "agy", "--skill", "sample")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.home / ".gemini/config/skills/sample").resolve(), self.skill)
        self.assertFalse((self.home / ".agents").exists())
        self.assertFalse((self.home / ".claude").exists())

    def test_all_cli_links_same_source_for_three_agents(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        for folder in (".agents/skills", ".claude/skills", ".gemini/config/skills"):
            self.assertEqual((self.home / folder / "sample").resolve(), self.skill)

    def test_custom_target_does_not_also_install_globally(self):
        target = self.root / "project/.agents/skills"
        result = self.run_cli("--agent", "agy", "--target", str(target))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((target / "sample").resolve(), self.skill)
        self.assertFalse(self.home.exists())


if __name__ == "__main__":
    unittest.main()
