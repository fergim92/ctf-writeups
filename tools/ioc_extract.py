from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
from urllib.parse import urlparse


PATTERNS = {
    "ipv4": re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"),
    "url": re.compile(r"https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+"),
    "domain": re.compile(r"\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b"),
    "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "sha256": re.compile(r"\b[a-fA-F0-9]{64}\b"),
}


def extract_iocs(text: str) -> dict[str, list[str]]:
    results: dict[str, set[str]] = defaultdict(set)
    for name, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            value = match.group(0).rstrip(".,;)")
            if name == "domain" and _looks_like_url_path(text, match.start()):
                continue
            results[name].add(value)

    for url in results.get("url", set()):
        host = urlparse(url).hostname
        if host:
            results["domain"].add(host)
    for email in results.get("email", set()):
        results["domain"].add(email.split("@", 1)[1])

    # Domains also appear inside URLs/emails; keep them but remove pure IP matches.
    results["domain"] = {item for item in results["domain"] if not PATTERNS["ipv4"].fullmatch(item)}
    return {name: sorted(values) for name, values in sorted(results.items()) if values}


def _looks_like_url_path(text: str, start: int) -> bool:
    previous = text[start - 1] if start > 0 else ""
    return previous in {"/", "\\"}


def render_markdown(iocs: dict[str, list[str]]) -> str:
    lines = ["# IOC extraction", ""]
    if not iocs:
        return "# IOC extraction\n\nNo IOCs found.\n"
    for category, values in iocs.items():
        lines.extend([f"## {category}", ""])
        lines.extend([f"- `{value}`" for value in values])
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Extract simple IOCs from a text file.")
    parser.add_argument("path", type=Path)
    parser.add_argument("--format", choices=["json", "md"], default="json")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    iocs = extract_iocs(args.path.read_text(encoding="utf-8"))
    if args.format == "md":
        print(render_markdown(iocs), end="")
    else:
        print(json.dumps(iocs, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
