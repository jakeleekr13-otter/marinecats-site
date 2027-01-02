#!/usr/bin/env python3
"""Rename the app and move the site to a new domain.

Usage: python3 _build/rename_site.py "New Name" new.domain.example [--dry-run]

Run it only when the old domain has a plan: the 1.0.0 App Store listing links to
it for support and privacy until a renamed version is released.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD, OLD_DOMAIN = "MarineCats", "marinecats.enheart.me"
SOURCES = ["_build/build_guides.py", "_build/build_landing.py", "privacy/index.html",
           "support/index.html", "CNAME", "robots.txt"]
PARTICLE = re.compile(r"(는|은|를|을|가|이|와|과|로|으로)(?![가-힣])")


def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry = "--dry-run" in sys.argv
    if len(args) != 2:
        sys.exit(__doc__)
    name, domain = args[0].strip(), args[1].strip().lower()
    if not 2 <= len(name) <= 30 or re.search(r"[\"'\\<>&{}\n]", name):
        sys.exit("The name needs 2 to 30 characters and no quotes, backslashes, braces, <, > or &.")
    if not re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)+", domain):
        sys.exit("Give the domain alone, such as example.enheart.me.")
    particles = 0
    for source in SOURCES:
        path = ROOT / source
        text = path.read_text(encoding="utf-8")
        particles += sum(1 for m in re.finditer(OLD, text) if PARTICLE.match(text, m.end()))
        new = text.replace(OLD_DOMAIN, domain).replace(OLD, name)
        if new != text:
            print(("Would change " if dry else "Changed ") + source)
            if not dry:
                path.write_text(new, encoding="utf-8")
    if not dry:
        for script in ["_build/build_guides.py", "_build/build_landing.py"]:
            subprocess.run([sys.executable, script], cwd=ROOT, check=True)
    print(f"\nCheck by hand: {particles} Korean particles after the name (은/는, 을/를, 이/가),")
    print("the icon files in assets/, DNS for the new domain, and Bing registration.")


if __name__ == "__main__":
    main()
