#!/usr/bin/env python3
"""Project checks for the qpaper skill and MQSECG-style templates."""

from __future__ import annotations

import filecmp
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".codex" / "skills" / "qpaper"
REFERENCES = SKILL / "references"
ASSETS = SKILL / "assets"
SNIPPETS = ASSETS / "snippets"


REQUIRED_FILES = [
        SKILL / "SKILL.md",
        ASSETS / "template_main.tex",
        ASSETS / "template_supplement.tex",
        SNIPPETS / "figure.tex",
        SNIPPETS / "wide_figure.tex",
        SNIPPETS / "table.tex",
        SNIPPETS / "theorem.tex",
        SNIPPETS / "algorithm.tex",
        SNIPPETS / "embedded_supplement.tex",
        SNIPPETS / "equation.tex",
        SNIPPETS / "appendix.tex",
        SNIPPETS / "bibliography.tex",
        SNIPPETS / "supplement_section.tex",
        REFERENCES / "style-guide.md",
        REFERENCES / "preamble-macros.md",
        REFERENCES / "figures-tables-algorithms.md",
        REFERENCES / "appendix-supplement.md",
        REFERENCES / "citation-bib.md",
        REFERENCES / "labels-refs.md",
        REFERENCES / "review-checklist.md",
        ROOT / "README.md",
        ROOT / "Roadmap.md",
        ROOT / "CLAUDE.md",
        ROOT / "Agent.md",
        ROOT / "template_main.tex",
        ROOT / "template_supplement.tex",
        ROOT / "pyproject.toml",
        ROOT / ".python-version",
]

REMOVED_ARTIFACTS = [
        ROOT / ".claude" / "skills" / "qpaper-writing.md",
        ROOT / ".claude" / "skills" / "qpaper-review.md",
        ROOT / "qpaper-writing.md",
        ROOT / "qpaper-writing-cn.md",
        SKILL / "scripts" / "init_qpaper.py",
]

BANNED_PATTERNS = [
        r"MSAECG",
        r"Never use raw",
        r"Never use `\\cite",
        r"Never write `\\mathbb",
        r"禁用\s*Python",
        r"禁止\s*Python",
        r"不要使用\s*\\cite",
        r"不能使用\s*\\cite",
]

REFERENCE_EXPECTATIONS = {
        REFERENCES / "style-guide.md": [
                "Rule Strength",
                "Template invariant",
                "Stable habit",
                "Local example",
        ],
        REFERENCES / "preamble-macros.md": [
                "Document Class",
                "Main-Paper Package Habit",
                "Supplement Package Habit",
                "Font Prefix System",
                "topic-specific commands as examples",
        ],
        REFERENCES / "figures-tables-algorithms.md": [
                "Common starting widths",
                "local habit for fast drafting",
                "Habits, not universal requirements",
                "algorithm2e",
        ],
        REFERENCES / "appendix-supplement.md": [
                "Bibliography Boundary",
                "Embedded Supplemental Material",
                r"\setcounter{proposition}{0}",
                r"\renewcommand{\thecorollary}",
        ],
        REFERENCES / "citation-bib.md": [
                "Raw `\\cite{Key}`",
                "compact author-year keys",
                "naming habit",
                "journal={Phys. Rev. A}",
                "@misc{supp",
        ],
        REFERENCES / "labels-refs.md": [
                "type prefixes",
                "Historical exceptions",
                "Raw `\\ref` is acceptable",
                "Equation Labels",
        ],
        REFERENCES / "review-checklist.md": [
                "Template Invariants",
                "Stable Habits",
                "Do Not Over-Enforce",
                "Do not require figure filenames like `fig1.png`",
        ],
}


class CheckFailure(Exception):
        pass


def rel(path: Path) -> str:
        return str(path.relative_to(ROOT))


def read(path: Path) -> str:
        return path.read_text(encoding="utf-8")


def assert_true(condition: bool, message: str) -> None:
        if not condition:
                raise CheckFailure(message)


def check_required_files() -> None:
        missing = [rel(path) for path in REQUIRED_FILES if not path.is_file()]
        assert_true(not missing, "Missing required files: " + ", ".join(missing))


def check_removed_artifacts() -> None:
        present = [rel(path) for path in REMOVED_ARTIFACTS if path.exists()]
        assert_true(not present, "Removed legacy artifacts still exist: " + ", ".join(present))


def check_template_sync() -> None:
        pairs = [
                (ROOT / "template_main.tex", ASSETS / "template_main.tex"),
                (ROOT / "template_supplement.tex", ASSETS / "template_supplement.tex"),
        ]
        for left, right in pairs:
                assert_true(
                        filecmp.cmp(left, right, shallow=False),
                        f"Template drift: {rel(left)} != {rel(right)}",
                )


def check_skill_indexes() -> None:
        skill = read(SKILL / "SKILL.md")
        required_refs = [
                "style-guide.md",
                "preamble-macros.md",
                "figures-tables-algorithms.md",
                "appendix-supplement.md",
                "citation-bib.md",
                "labels-refs.md",
                "review-checklist.md",
        ]
        for item in required_refs:
                assert_true(item in skill, f"SKILL.md does not index {item}")

        assert_true("Rule Strength" in skill, "SKILL.md must explain rule strength")
        assert_true("Python is allowed" in skill, "SKILL.md must allow Python for checks/automation")
        assert_true("copy-command" in skill, "SKILL.md must keep initialization copy-command based")

        readme = read(ROOT / "README.md")
        roadmap = read(ROOT / "Roadmap.md")
        for item in required_refs:
                assert_true(item in readme, f"README.md does not index {item}")
                assert_true(item in roadmap, f"Roadmap.md does not index {item}")


def check_reference_coverage() -> None:
        for path, expected in REFERENCE_EXPECTATIONS.items():
                text = read(path)
                for needle in expected:
                        assert_true(needle in text, f"{rel(path)} missing expected content: {needle}")


def check_banned_hardening() -> None:
        paths = [
                SKILL / "SKILL.md",
                *REFERENCES.glob("*.md"),
                ROOT / "README.md",
                ROOT / "Roadmap.md",
                ROOT / "CLAUDE.md",
                ROOT / "Agent.md",
        ]
        violations: list[str] = []
        for path in paths:
                text = read(path)
                for pattern in BANNED_PATTERNS:
                        if re.search(pattern, text):
                                violations.append(f"{rel(path)} matches {pattern!r}")
        assert_true(not violations, "Banned over-hardening text found: " + "; ".join(violations))


def check_templates_core_latex() -> None:
        main = read(ROOT / "template_main.tex")
        supp = read(ROOT / "template_supplement.tex")
        for name, text in [("template_main.tex", main), ("template_supplement.tex", supp)]:
                assert_true(
                        text.startswith(r"\documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}"),
                        f"{name} does not start with the qpaper PRA documentclass",
                )
                for macro in [r"\newtheorem{theorem}", r"\newcommand{\eref}", r"\newcommand{\rcite}", r"\def\<"]:
                        assert_true(macro in text, f"{name} missing {macro}")

        assert_true(r"\bibliography{ref}" in main, "template_main.tex missing bibliography block")
        assert_true(r"\externaldocument{<main_tex_filename>}" in supp, "template_supplement.tex missing externaldocument placeholder")


def check_supplement_counters() -> None:
        targets = [
                ROOT / "template_main.tex",
                ROOT / "template_supplement.tex",
                SNIPPETS / "embedded_supplement.tex",
                REFERENCES / "appendix-supplement.md",
        ]
        counters = ["equation", "figure", "table", "theorem", "lemma", "proposition", "corollary", "section"]
        for path in targets:
                text = read(path)
                for counter in counters:
                        assert_true(
                                rf"\renewcommand{{\the{counter}}}{{S\arabic{{{counter}}}}}" in text,
                                f"{rel(path)} missing S-prefix renewcommand for {counter}",
                        )
                for counter in ["equation", "figure", "table", "theorem", "lemma", "proposition", "corollary", "section"]:
                        assert_true(
                                rf"\setcounter{{{counter}}}{{0}}" in text,
                                f"{rel(path)} missing reset for {counter}",
                        )


def check_snippets() -> None:
        expectations = {
                "figure.tex": [r"\begin{figure}[tb]", r"\includegraphics[width=0.48\textwidth]", r"\label{fig:"],
                "wide_figure.tex": [r"\begin{figure*}", r"\includegraphics[width=0.8\textwidth]", r"\label{fig:"],
                "table.tex": [r"\begin{table*}", r"\renewcommand{\arraystretch}{1.8}", r"\label{tab:"],
                "theorem.tex": [r"\begin{theorem}\label{thm:", r"\begin{proof}[Proof of \thref"],
                "algorithm.tex": [r"\SetAlgoLined", r"\SetKwInOut{Input}{Input}", r"\label{alg:"],
                "bibliography.tex": [r"\bibliography{ref}", r"\let\oldaddcontentsline"],
                "supplement_section.tex": [r"\section{Proof of \eref", r"\label{sup:"],
                "appendix.tex": [r"\renewcommand{\theequation}{A\arabic{equation}}", r"\emph{Appendix A:"],
                "equation.tex": [r"\begin{equation}\label{eq:"],
        }
        for filename, needles in expectations.items():
                text = read(SNIPPETS / filename)
                for needle in needles:
                        assert_true(needle in text, f"{filename} missing {needle}")


def check_copy_initialization() -> None:
        with tempfile.TemporaryDirectory() as tmp:
                tmpdir = Path(tmp)
                main_target = tmpdir / "paper.tex"
                supp_target = tmpdir / "paper_supplement.tex"
                shutil.copy2(ASSETS / "template_main.tex", main_target)
                shutil.copy2(ASSETS / "template_supplement.tex", supp_target)
                assert_true(main_target.exists(), "main template copy failed")
                assert_true(supp_target.exists(), "supplement template copy failed")
                assert_true(read(main_target).startswith(r"\documentclass[aps,pra"), "copied main has wrong documentclass")
                assert_true(read(supp_target).startswith(r"\documentclass[aps,pra"), "copied supplement has wrong documentclass")
                assert_true(r"\externaldocument{<main_tex_filename>}" in read(supp_target), "copied supplement missing externaldocument placeholder")


def run_latexmk(tmpdir: Path, tex_name: str) -> None:
        result = subprocess.run(
                [
                        "latexmk",
                        "-pdf",
                        "-interaction=nonstopmode",
                        "-halt-on-error",
                        tex_name,
                ],
                cwd=tmpdir,
                check=False,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                timeout=120,
        )
        if result.returncode != 0:
                tail = "\n".join(result.stdout.splitlines()[-40:])
                raise CheckFailure(f"latexmk failed for {tex_name}:\n{tail}")

        pdf = tmpdir / tex_name.replace(".tex", ".pdf")
        assert_true(pdf.exists(), f"latexmk did not create {pdf.name}")


def check_latex_compile() -> None:
        if shutil.which("latexmk") is None:
                print("SKIP LaTeX compile: latexmk not found")
                return

        with tempfile.TemporaryDirectory() as tmp:
                tmpdir = Path(tmp)
                shutil.copy2(ROOT / "template_main.tex", tmpdir / "template_main.tex")
                shutil.copy2(ROOT / "template_supplement.tex", tmpdir / "template_supplement.tex")
                shutil.copy2(ROOT / "ref.bib", tmpdir / "ref.bib")
                run_latexmk(tmpdir, "template_main.tex")
                run_latexmk(tmpdir, "template_supplement.tex")


def check_python_metadata() -> None:
        pyproject = read(ROOT / "pyproject.toml")
        pyversion = read(ROOT / ".python-version").strip()
        assert_true("requires-python" in pyproject, "pyproject.toml missing requires-python")
        assert_true(bool(pyversion), ".python-version is empty")


CHECKS = [
        ("required files", check_required_files),
        ("removed legacy artifacts", check_removed_artifacts),
        ("template sync", check_template_sync),
        ("skill indexes", check_skill_indexes),
        ("reference coverage", check_reference_coverage),
        ("banned hardening text", check_banned_hardening),
        ("core LaTeX template content", check_templates_core_latex),
        ("supplement counters", check_supplement_counters),
        ("snippets", check_snippets),
        ("copy initialization", check_copy_initialization),
        ("LaTeX compile", check_latex_compile),
        ("Python metadata", check_python_metadata),
]


def main() -> int:
        failures: list[str] = []
        for name, check in CHECKS:
                try:
                        check()
                        print(f"PASS {name}")
                except CheckFailure as exc:
                        failures.append(f"{name}: {exc}")
                        print(f"FAIL {name}: {exc}")

        if failures:
                print("\nFailures:")
                for failure in failures:
                        print(f"- {failure}")
                return 1

        print("\nAll qpaper checks passed.")
        return 0


if __name__ == "__main__":
        sys.exit(main())
