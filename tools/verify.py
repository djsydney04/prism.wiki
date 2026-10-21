#!/usr/bin/env python3
"""Check wiki links and optionally compile every Rust snippet without running it."""
import argparse
from collections import Counter
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit


def headings(content):
    counts = Counter()
    anchors = set()
    fenced = False
    for line in content.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and (match := re.match(r"^#{1,6}\s+(.+)", line)):
            text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", match[1])
            slug = re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")
            number = counts[slug]
            counts[slug] += 1
            anchors.add(slug + (f"-{number}" if number else ""))
    return anchors


def verify(wiki):
    pages = {path.stem: path for path in wiki.glob("*.md")}
    failures = []
    snippet_count = 0
    for page, path in pages.items():
        content = path.read_text()
        snippet_count += len(re.findall(r"^```rust\b", content, re.M))
        # Links inside code fences are literal example content, not wiki links.
        prose = re.sub(r"```.*?```", "", content, flags=re.S)
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", prose):
            parts = urlsplit(target)
            if parts.scheme or parts.netloc:
                continue
            dest = unquote(parts.path)
            if dest.startswith("tools/"):
                if not (wiki / dest).is_file():
                    failures.append(f"{page}: missing file {dest}")
                continue
            dest = dest.removesuffix(".md") or page
            if dest not in pages:
                failures.append(f"{page}: missing page {dest}")
            elif parts.fragment and unquote(parts.fragment) not in headings(pages[dest].read_text()):
                failures.append(f"{page}: missing anchor {dest}#{parts.fragment}")
        if content.count("```") % 2:
            failures.append(f"{page}: unbalanced code fence")
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"Verified {len(pages)} Markdown pages and {snippet_count} Rust snippets; all internal links resolve.")


def compile_examples(wiki, source):
    with tempfile.TemporaryDirectory(prefix="prism-wiki-examples-") as temporary:
        package = Path(temporary)
        (package / "src").mkdir()
        (package / "pages").mkdir()
        manifests = ["[package]", 'name = "prism-wiki-examples"', 'version = "0.0.0"', 'edition = "2021"', "", "[dependencies]"]
        for crate in ["core", "openai", "gemini", "groq"]:
            name = "prism-ai-core" if crate == "core" else f"prism-{crate}"
            manifests.append(f'{name} = {{ path = "{source / "crates" / crate}" }}')
        manifests += ['tokio = { version = "1", features = ["macros", "rt-multi-thread", "time", "sync"] }',
                      'futures-util = "0.3"', 'serde_json = "1"', 'serde = { version = "1", features = ["derive"] }',
                      'rustls = { version = "0.23", default-features = false, features = ["ring", "std", "tls12"] }',
                      'webpki-roots = "1.0.10"']
        (package / "Cargo.toml").write_text("\n".join(manifests) + "\n")
        modules = []
        for index, path in enumerate(sorted(wiki.glob("*.md"))):
            content = path.read_text()
            if "```rust" not in content:
                continue
            # Force no_run: compile requests but never contact a provider.
            content = re.sub(r"^```rust[^\n]*", "```rust,no_run", content, flags=re.M)
            target = package / "pages" / path.name
            target.write_text(content)
            modules.append(f'#[doc = include_str!("../pages/{path.name}")] pub mod page_{index} {{}}')
        (package / "src/lib.rs").write_text("\n".join(modules) + "\n")
        environment = dict(os.environ)
        environment["PATH"] = str(Path.home() / ".cargo/bin") + os.pathsep + environment.get("PATH", "")
        environment["CARGO_TARGET_DIR"] = str(source / "target")
        subprocess.run(["cargo", "test", "--doc", "--offline", "--manifest-path", str(package / "Cargo.toml")],
                       env=environment, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compile", type=Path, metavar="PRISM_SOURCE")
    args = parser.parse_args()
    wiki = Path(__file__).resolve().parent.parent
    verify(wiki)
    if args.compile:
        compile_examples(wiki, args.compile.resolve())
