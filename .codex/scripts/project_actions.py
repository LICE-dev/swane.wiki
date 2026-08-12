"""Portable Local Environment actions for the SWANe GitHub wiki."""

import argparse
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote


PROJECT_ROOT = Path(__file__).resolve().parents[2]
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def check_links():
    broken = []
    markdown_files = sorted(PROJECT_ROOT.glob("*.md"))
    for markdown_file in markdown_files:
        lines = markdown_file.read_text(encoding="utf-8").splitlines()
        for line_number, line in enumerate(lines, 1):
            for match in MARKDOWN_LINK.finditer(line):
                target = match.group(1).strip().strip("<>")
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path_part = unquote(target.split("#", 1)[0].split("?", 1)[0]).lstrip("/\\")
                if not path_part:
                    continue
                candidate = markdown_file.parent / path_part
                if not candidate.exists() and not candidate.with_suffix(".md").exists():
                    broken.append((markdown_file.name, line_number))

    if broken:
        for filename, line_number in broken:
            print("Broken local link in {0}:{1}".format(filename, line_number))
        raise SystemExit("Found {0} broken local wiki link(s).".format(len(broken)))
    print("Checked {0} Markdown pages: local links are valid.".format(len(markdown_files)))


def changed_pages():
    safe_directory = "safe.directory={0}".format(PROJECT_ROOT)
    subprocess.run(
        ["git", "-c", safe_directory, "status", "--short", "--branch"],
        cwd=PROJECT_ROOT,
        check=True,
    )
    subprocess.run(
        ["git", "-c", safe_directory, "diff", "--stat"],
        cwd=PROJECT_ROOT,
        check=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("setup", "check-links", "changed-pages"))
    action = parser.parse_args().action

    if action == "setup":
        print("Wiki validation environment ready; no third-party dependencies are required.")
    elif action == "check-links":
        check_links()
    elif action == "changed-pages":
        changed_pages()


if __name__ == "__main__":
    main()
