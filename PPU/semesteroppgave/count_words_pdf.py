#!/usr/bin/env python3
"""Count visible words in chapters 1--4 of main.pdf.

The input is the compiled PDF, not the LaTeX source.  The extraction rules are
kept here so the reported count can be reproduced after later edits.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


PDF = Path(__file__).with_name("main.pdf")
CHAPTERS = {
    "1": "Innledning og presentasjon av problemstillingen",
    "2": "Analyse av undervisningsmetodene",
    "3": "Forbedring av undervisningsopplegget",
    "4": "Konklusjon",
}

HEADINGS = {
    "1.1    Presentasjon av klassen",
    "1.2    Presentasjon av undervisningopplegget",
    "Mål for undervisningsopplegget",
    "Forutsetninger",
    "Kort om undervisningsopplegget",
    "Tavleundervisning",
    "Gul-lapp",
    "Vertikal tavle",
    "Elevenes algebraiske analogier, strategier og misoppfatninger",
    "Litt om tilpasset opplæring",
    "Den sterke eleven",
    "Den svake eleven",
}


def pdf_lines() -> list[str]:
    result = subprocess.run(
        ["pdftotext", "-layout", "-nopgbrk", str(PDF), "-"],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.splitlines()


def chapter_lines(lines: list[str]) -> dict[str, list[str]]:
    heading = re.compile(r"^\s*([1-5])\s+(.*\S)\s*$")
    found: dict[str, list[str]] = {key: [] for key in CHAPTERS}
    current: str | None = None
    for line in lines:
        if line.strip() == "Referanser":
            current = None
        match = heading.match(line)
        if match and match.group(1) in CHAPTERS:
            current = match.group(1)
            continue
        if match and match.group(1) == "5":
            current = None
        if current is not None:
            found[current].append(line)
    return found


def is_math_only(line: str) -> bool:
    """Identify displayed equations and equation labels, but not prose."""
    text = line.strip()
    if not text or re.fullmatch(r"\d+", text):
        return True
    # A line containing normal words is prose, even if it also contains math.
    normal_words = re.findall(r"[A-Za-zÆØÅæøå]{2,}", text)
    return not normal_words


def count_words(lines: list[str]) -> int:
    # Join words split by a PDF line ending: "ungdoms-\nkolen" -> "ungdomskolen".
    joined: list[str] = []
    for line in lines:
        if joined and joined[-1].endswith("-") and line.strip():
            joined[-1] = joined[-1][:-1] + line.strip()
        else:
            joined.append(line)

    count = 0
    for line in joined:
        if line.strip() in HEADINGS:
            continue
        if is_math_only(line):
            continue
        for token in line.split():
            token = token.strip("•‣")
            if not token or re.fullmatch(r"[(){}\[\],.;:!?]+", token):
                continue
            # Standalone equation fragments and equation labels are excluded.
            if "=" in token or re.search(r"[√∫×·]|\^", token):
                continue
            if re.fullmatch(r"(?:[0-9]+[A-Za-z]|[A-Za-z][0-9]+)", token):
                continue
            count += 1
    return count


def main() -> int:
    chapters = chapter_lines(pdf_lines())
    totals = {key: count_words(value) for key, value in chapters.items()}
    for key, title in CHAPTERS.items():
        print(f"Kapittel {key} – {title}: {totals[key]}")
    print(f"Totalt: {sum(totals.values())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
