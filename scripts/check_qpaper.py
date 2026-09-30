#!/usr/bin/env python3
"""Check the source archive, portable skill, and isolated LaTeX workflow.

No third-party Python dependencies. This does not audit scientific claims or
compile the original papers. Missing TeX tools are SKIP, never a compile PASS.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REFERENCE_NAMES = (
        "style-guide.md", "preamble-macros.md", "citation-bib.md",
        "labels-refs.md", "appendix-supplement.md",
        "figures-tables-algorithms.md", "review-checklist.md", "source-evidence.md",
)
SNIPPET_NAMES = (
        "equation.tex", "theorem.tex", "figure.tex", "wide_figure.tex",
        "table.tex", "algorithm.tex", "appendix.tex", "bibliography.tex",
        "embedded_supplement.tex", "supplement_section.tex",
)
COPY_FILES = {
        "template_main.tex": "main.tex",
        "template_supplement.tex": "supplement.tex",
        "qpaper-preamble.tex": "qpaper-preamble.tex",
        "ref.bib": "ref.bib",
}
PROBLEM_LOG = re.compile(
        r"(?:Citation|Reference)[^\n]*undefined|There were undefined references|"
        r"Undefined control sequence|multiply[ -]defined|"
        r"destination with the same identifier|Overfull \\[hv]box|"
        r"Token not allowed in a PDF string",
        re.IGNORECASE,
)


class CheckFailure(Exception):
        """A reproducible structural or build failure."""


class CheckSkip(Exception):
        """A validation step could not run in this environment."""


def require(condition: bool, message: str) -> None:
        if not condition:
                raise CheckFailure(message)


def text(path: Path) -> str:
        return path.read_text(encoding="utf-8")


def required_paths(root: Path) -> list[Path]:
        skill = root / "skills/qpaper"
        return [
                root / name for name in (
                        "README.md", "AGENTS.md", "Roadmap.md", "pyproject.toml",
                        "docs/conventions.md", "docs/using-the-skill.md", "src/README.md",
                        "src/mqsecg/SOURCE.json", "src/2606.20003/SOURCE.json",
                )
        ] + [skill / "SKILL.md"] + [
                skill / "references" / name for name in REFERENCE_NAMES
        ] + [skill / "assets" / name for name in COPY_FILES] + [
                skill / "assets/snippets" / name for name in SNIPPET_NAMES
        ]


def check_required_files(root: Path) -> None:
        missing = [str(p.relative_to(root)) for p in required_paths(root) if not p.is_file()]
        require(not missing, "Missing required files: " + ", ".join(missing))


def check_layout(root: Path) -> None:
        skill = root / "skills/qpaper"
        for name in (".agents/skills/qpaper", ".codex/skills/qpaper"):
                alias = root / name
                require(alias.is_symlink(), f"{name} must be a single-source symlink")
                require(alias.resolve() == skill.resolve(), f"Broken/wrong alias: {name}")
        for name in (
                "MQSECG.tex", "supplement.tex", "ref.bib", "template_main.tex",
                "template_supplement.tex", "CLAUDE.md", "Agent.md",
        ):
                require(not (root / name).exists(), f"Unexpected root duplicate: {name}")


def markdown_targets(path: Path) -> list[str]:
        content = re.sub(r"```[^\n]*\n.*?```", "", text(path), flags=re.DOTALL)
        # Only local inline links used by this project; exclude inline code.
        content = re.sub(r"`[^`\n]*`", "", content)
        return re.findall(r"!?\[[^\]\n]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", content)


def check_markdown_links(directory: Path, boundary: Path | None = None) -> None:
        for path in directory.rglob("*.md"):
                for target in markdown_targets(path):
                        parsed = urlsplit(target.strip("<>"))
                        if parsed.scheme or parsed.netloc or not parsed.path:
                                continue
                        destination = (path.parent / unquote(parsed.path)).resolve()
                        if boundary is not None:
                                require(destination.is_relative_to(boundary.resolve()),
                                        f"Skill link escapes its bundle: {path}: {target}")
                        require(destination.exists(), f"Broken Markdown link: {path}: {target}")


def check_skill(root: Path) -> None:
        skill = root / "skills/qpaper"
        content = text(skill / "SKILL.md")
        frontmatter = re.match(r"\A---\n(.*?)\n---\n", content, re.DOTALL)
        require(frontmatter is not None, "SKILL.md has no valid frontmatter")
        fields = frontmatter.group(1)
        name = re.search(r"^name:\s*(.+)$", fields, re.MULTILINE)
        description = re.search(r"^description:\s*(.+)$", fields, re.MULTILINE)
        require(name is not None and name.group(1).strip() == "qpaper", "Wrong skill name")
        require(description is not None and 0 < len(description.group(1)) <= 1024,
                "Skill description must be nonempty and <=1024 characters")
        indexed = {
                (skill / urlsplit(link).path).resolve()
                for link in markdown_targets(skill / "SKILL.md")
                if not urlsplit(link).scheme
        }
        for filename in REFERENCE_NAMES:
                require((skill / "references" / filename).resolve() in indexed,
                        f"Reference not reachable from SKILL.md: {filename}")
        check_markdown_links(skill, boundary=skill)
        # The portable installed copy must not depend on repository-relative files.
        with tempfile.TemporaryDirectory(prefix="qpaper-skill-") as tmp:
                installed = Path(tmp) / ".agents/skills/qpaper"
                shutil.copytree(skill, installed)
                check_markdown_links(installed, boundary=installed)


def check_repository_links(root: Path) -> None:
        for filename in ("README.md", "Roadmap.md", "AGENTS.md"):
                for target in markdown_targets(root / filename):
                        parsed = urlsplit(target)
                        if not parsed.scheme and parsed.path:
                                require((root / unquote(parsed.path)).exists(),
                                        f"Broken root link: {filename}: {target}")
        check_markdown_links(root / "docs")
        check_markdown_links(root / "src")


def check_sources(root: Path) -> None:
        manifests = sorted((root / "src").glob("*/SOURCE.json"))
        require(len(manifests) >= 2, "Expected at least two source manifests")
        for manifest in manifests:
                data = json.loads(text(manifest))
                files = data.get("files")
                require(isinstance(files, dict) and bool(files), f"Empty manifest: {manifest}")
                require(data.get("main") in files and data.get("bibliography") in files,
                        f"Main/bibliography must be archived payload files: {manifest}")
                require(bool(data.get("title")) and bool(data.get("provenance")),
                        f"Source provenance missing: {manifest}")
                for filename, expected in files.items():
                        payload = manifest.parent / filename
                        require(not Path(filename).is_absolute()
                                and payload.resolve().is_relative_to(manifest.parent.resolve()),
                                f"Unsafe source path: {manifest}: {filename}")
                        require(isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{64}", expected),
                                f"Invalid SHA-256: {manifest}: {filename}")
                        require(payload.is_file(), f"Missing source payload: {payload}")
                        actual = hashlib.sha256(payload.read_bytes()).hexdigest()
                        require(actual == expected, f"Source hash mismatch: {payload}")


def initialize(skill: Path, target: Path) -> None:
        """Exercise the documented copies; refuse overwrite before any write."""
        assets = skill / "assets"
        for source, destination in COPY_FILES.items():
                require((assets / source).is_file(), f"Missing initialization asset: {source}")
                require(not (target / destination).exists() and not (target / destination).is_symlink(),
                        f"Refusing to overwrite: {target / destination}")
        target.mkdir(parents=True, exist_ok=True)
        for source, destination in COPY_FILES.items():
                shutil.copy2(assets / source, target / destination)


def check_copy_workflow(root: Path) -> None:
        with tempfile.TemporaryDirectory(prefix="qpaper-copy-") as tmp:
                base = Path(tmp)
                installed = base / "paper/.agents/skills/qpaper"
                shutil.copytree(root / "skills/qpaper", installed)
                target = base / "paper"
                initialize(installed, target)
                for source, destination in COPY_FILES.items():
                        require((target / destination).read_bytes() == (installed / "assets" / source).read_bytes(),
                                f"Copied template changed: {destination}")


def validate_log(log: Path) -> None:
        match = PROBLEM_LOG.search(text(log))
        require(match is None, f"Unresolved LaTeX problem in {log.name}: {match.group(0) if match else ''}")


def run_latexmk(directory: Path, filename: str) -> None:
        try:
                result = subprocess.run(
                        ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", filename],
                        cwd=directory, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                        text=True, timeout=120, check=False,
                )
        except subprocess.TimeoutExpired as exc:
                raise CheckFailure(f"LaTeX build timed out for {filename}") from exc
        require(result.returncode == 0,
                f"latexmk failed for {filename}:\n" + "\n".join(result.stdout.splitlines()[-35:]))
        require((directory / Path(filename).with_suffix(".pdf")).is_file(), f"Missing PDF: {filename}")
        validate_log(directory / Path(filename).with_suffix(".log"))


def check_latex_compile(root: Path) -> None:
        if not shutil.which("latexmk") or not shutil.which("pdflatex"):
                raise CheckSkip("latexmk/pdflatex not available; templates not compiled")
        with tempfile.TemporaryDirectory(prefix="qpaper-build-") as tmp:
                directory = Path(tmp)
                initialize(root / "skills/qpaper", directory)
                run_latexmk(directory, "main.tex")
                run_latexmk(directory, "supplement.tex")
                # Exercise internal references in optional embedded SM too.
                embedded = text(directory / "main.tex").replace(
                        r"\end{document}",
                        text(root / "skills/qpaper/assets/snippets/embedded_supplement.tex")
                        + "\n" + r"\begin{equation}\label{eq:embedded}P^2=P.\end{equation}"
                        + "\n" + r"See \eref{eq:embedded}." + "\n" + r"\end{document}",
                )
                (directory / "embedded.tex").write_text(embedded, encoding="utf-8")
                run_latexmk(directory, "embedded.tex")
                # Verify ordinary/narrative citation syntax against two real,
                # source-verified entries. This fixture is not shipped in assets.
                bibliography = text(root / "src/mqsecg/ref.bib")
                entries = re.findall(
                        r"^@article\{(?:HuangKP20|Zhu17),.*?(?=^@|\Z)",
                        bibliography, flags=re.MULTILINE | re.DOTALL,
                )
                require(len(entries) == 2, "Missing verified citation fixtures")
                (directory / "ref.bib").write_text("\n".join(entries), encoding="utf-8")
                citations = text(directory / "main.tex").replace(
                        r"\end{document}",
                        r"Citation syntax examples: \cite{HuangKP20}, \rcite{Zhu17}, "
                        + r"and \rscite{HuangKP20,Zhu17}." + "\n"
                        + r"\bibliography{ref}" + "\n" + r"\end{document}",
                )
                (directory / "citations.tex").write_text(citations, encoding="utf-8")
                run_latexmk(directory, "citations.tex")


CHECKS = (
        ("required files", check_required_files),
        ("single-source layout", check_layout),
        ("portable skill/frontmatter/links", check_skill),
        ("repository documentation links", check_repository_links),
        ("original source SHA-256", check_sources),
        ("installed-skill copy workflow", check_copy_workflow),
        ("main + standalone/embedded SM + citations compilation", check_latex_compile),
)


def main(argv: list[str] | None = None) -> int:
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("--require-latex", action="store_true", help="Treat unavailable TeX as failure")
        args = parser.parse_args(argv)
        failures = []
        skipped = []
        for name, check in CHECKS:
                try:
                        check(ROOT)
                        print(f"PASS {name}")
                except CheckSkip as exc:
                        skipped.append(name)
                        print(f"SKIP {name}: {exc}")
                        if args.require_latex:
                                failures.append(f"{name}: {exc}")
                except (CheckFailure, OSError, ValueError) as exc:
                        failures.append(f"{name}: {exc}")
                        print(f"FAIL {name}: {exc}")
        if failures:
                print(f"\n{len(failures)} check(s) failed.")
                return 1
        print(f"\nAll available checks passed; {len(skipped)} skipped.")
        return 0


if __name__ == "__main__":
        sys.exit(main())
