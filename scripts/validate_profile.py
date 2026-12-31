#!/usr/bin/env python3
"""Validate the GitHub profile README and its locally referenced SVG assets."""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SNAKE_URL = "https://raw.githubusercontent.com/soobujmiah/soobujmiah/output/github-contribution-grid-snake-dark.svg"
IDENTITY_ASSETS = (
    "identity-android-wide.svg",
    "identity-local-ai-wide.svg",
    "identity-linux-wide.svg",
)


def validate() -> list[str]:
    errors: list[str] = []
    if not README.is_file():
        return ["README.md is missing"]

    content = README.read_text(encoding="utf-8")
    local_refs = re.findall(r"""(?:src|href)=[\"'](\\./assets/[^\"']+)[\"']""", content)
    if not local_refs:
        errors.append("No local asset references were found")

    for reference in local_refs:
        path = ROOT / reference.removeprefix("./")
        if not path.is_file():
            errors.append(f"Missing local asset: {reference}")
            continue
        if path.suffix.lower() == ".svg":
            try:
                ET.parse(path)
            except ET.ParseError as exc:
                errors.append(f"Invalid SVG XML: {reference}: {exc}")

    if content.count("<details>") != 5 or content.count("<summary>") != 5:
        errors.append("Expected exactly five native project disclosure sections")
    if "SELECTED WORK · PROJECT SCOPE · IMPLEMENTATION EVIDENCE" in content:
        errors.append("Retired projects subtitle is still present")
    if SNAKE_URL not in content:
        errors.append("Contribution snake image reference is missing")
    if len(re.findall(r"""src=[\"']\\./assets/icon-[^\"']+-live\\.svg[\"']""", content)) != 13:
        errors.append("Expected exactly 13 live technology icon references")
    for asset in IDENTITY_ASSETS:
        if f"./assets/{asset}" not in content:
            errors.append(f"Required identity illustration is missing: {asset}")

    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print(f"ERROR: {problem}", file=sys.stderr)
        raise SystemExit(1)
    print("Profile validation passed: README structure, local assets and SVG XML are valid.")
