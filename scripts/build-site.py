#!/usr/bin/env python3
"""Copy only public website files into Netlify's publish directory."""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / ".publish"
DIRECTORIES = {"assets", ".well-known", "ca", "en", "eu", "gl", "movil"}
FILES = {
    "_headers", "_redirects", "app-ads.txt", "favicon.ico", "license.xml",
    "llms.txt", "llms-full.txt", "og.png", "robots.txt", "site.webmanifest",
    "sitemap.xml",
}


def build():
    if OUTPUT.is_symlink():
        raise RuntimeError("Publish directory must not be a symlink")
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    for source in sorted(ROOT.iterdir()):
        if source.is_symlink():
            continue
        if source.is_dir() and source.name in DIRECTORIES:
            for entry in source.rglob("*"):
                if entry.is_symlink():
                    raise RuntimeError(f"Symlink in public directory: {entry.relative_to(ROOT)}")
            shutil.copytree(source, OUTPUT / source.name)
        elif source.is_file() and (
            source.name in FILES or source.suffix == ".html"
            or re.fullmatch(r"[0-9a-f]{32}\.txt", source.name)
        ):
            shutil.copy2(source, OUTPUT / source.name)
    print(f"Published {sum(p.is_file() for p in OUTPUT.rglob('*'))} public files to .publish/")


if __name__ == "__main__":
    build()
