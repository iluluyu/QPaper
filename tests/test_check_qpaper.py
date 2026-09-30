"""Behavioral regression tests for the archive/skill checker."""

from __future__ import annotations

import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_qpaper", ROOT / "scripts/check_qpaper.py")
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


class QPaperChecks(unittest.TestCase):
        def setUp(self) -> None:
                self.temporary = tempfile.TemporaryDirectory(prefix="qpaper-test-")
                self.addCleanup(self.temporary.cleanup)
                self.base = Path(self.temporary.name)

        def copy_skill(self) -> Path:
                skill = self.base / "project/.agents/skills/qpaper"
                shutil.copytree(ROOT / "skills/qpaper", skill)
                return skill

        def test_portable_bundle_has_no_external_links(self) -> None:
                skill = self.copy_skill()
                checker.check_markdown_links(skill, boundary=skill)

        def test_broken_bundled_link_fails(self) -> None:
                skill = self.copy_skill()
                with (skill / "SKILL.md").open("a", encoding="utf-8") as handle:
                        handle.write("\n[broken](references/not-here.md)\n")
                with self.assertRaisesRegex(checker.CheckFailure, "Broken Markdown link"):
                        checker.check_markdown_links(skill, boundary=skill)

        def test_external_repository_dependency_fails(self) -> None:
                skill = self.copy_skill()
                external = self.base / "secret.md"
                external.write_text("outside the skill", encoding="utf-8")
                with (skill / "SKILL.md").open("a", encoding="utf-8") as handle:
                        handle.write(f"\n[outside]({external})\n")
                with self.assertRaisesRegex(checker.CheckFailure, "escapes its bundle"):
                        checker.check_markdown_links(skill, boundary=skill)

        def test_missing_copy_asset_fails_before_writing(self) -> None:
                skill = self.copy_skill()
                (skill / "assets/qpaper-preamble.tex").unlink()
                target = self.base / "new-paper"
                with self.assertRaisesRegex(checker.CheckFailure, "Missing initialization asset"):
                        checker.initialize(skill, target)
                self.assertFalse(target.exists())

        def test_copy_does_not_overwrite_manuscript(self) -> None:
                skill = self.copy_skill()
                target = self.base / "new-paper"
                target.mkdir()
                (target / "main.tex").write_text("User manuscript", encoding="utf-8")
                with self.assertRaisesRegex(checker.CheckFailure, "Refusing to overwrite"):
                        checker.initialize(skill, target)
                self.assertEqual((target / "main.tex").read_text(), "User manuscript")
                self.assertFalse((target / "supplement.tex").exists())

        def test_initialized_project_includes_dependencies(self) -> None:
                skill = self.copy_skill()
                target = self.base / "new-paper"
                checker.initialize(skill, target)
                self.assertEqual(set(p.name for p in target.iterdir()), set(checker.COPY_FILES.values()))

        def test_archive_change_is_detected(self) -> None:
                shutil.copytree(ROOT / "src", self.base / "src")
                checker.check_sources(self.base)
                with (self.base / "src/mqsecg/MQSECG.tex").open("ab") as handle:
                        handle.write(b"\n% accidental edit\n")
                with self.assertRaisesRegex(checker.CheckFailure, "Source hash mismatch"):
                        checker.check_sources(self.base)

        def test_manifest_path_cannot_escape_source(self) -> None:
                shutil.copytree(ROOT / "src", self.base / "src")
                manifest = self.base / "src/mqsecg/SOURCE.json"
                data = json.loads(manifest.read_text())
                data["files"]["../../outside.tex"] = "0" * 64
                manifest.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaisesRegex(checker.CheckFailure, "Unsafe source path"):
                        checker.check_sources(self.base)

        def test_unresolved_references_and_duplicate_destinations_fail(self) -> None:
                log = self.base / "main.log"
                for warning in (
                        "LaTeX Warning: Reference `eq:missing' on page 1 undefined",
                        "LaTeX Warning: Citation `Key' on page 1 undefined",
                        "pdfTeX warning: destination with the same identifier",
                        "Overfull \\hbox (10pt too wide)",
                ):
                        with self.subTest(warning=warning):
                                log.write_text(warning, encoding="utf-8")
                                with self.assertRaises(checker.CheckFailure):
                                        checker.validate_log(log)

        def test_missing_latex_is_skip_not_success(self) -> None:
                with patch.object(checker.shutil, "which", return_value=None):
                        with self.assertRaises(checker.CheckSkip):
                                checker.check_latex_compile(ROOT)

        @unittest.skipUnless(shutil.which("latexmk") and shutil.which("pdflatex"), "TeX tools unavailable")
        def test_templates_really_compile(self) -> None:
                checker.check_latex_compile(ROOT)


if __name__ == "__main__":
        unittest.main()
