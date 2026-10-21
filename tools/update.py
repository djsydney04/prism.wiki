#!/usr/bin/env python3
"""Refresh source-derived wiki pages. Usage: python3 tools/update.py /path/to/prism"""
import argparse
import os
from pathlib import Path
import re
import subprocess
from html.parser import HTMLParser
from urllib.parse import urljoin


class Node:
    def __init__(self, tag="", attrs=(), parent=None):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children = []

    def text(self):
        return "".join(c.text() if isinstance(c, Node) else c for c in self.children)

    def find(self, predicate):
        for child in self.children:
            if isinstance(child, Node):
                if predicate(child):
                    yield child
                yield from child.find(predicate)

    def has_class(self, name):
        return name in self.attrs.get("class", "").split()


class Tree(HTMLParser):
    def __init__(self, content):
        super().__init__(convert_charrefs=True)
        self.root = self.current = Node()
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.current)
        self.current.children.append(node)
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.current = node

    def handle_endtag(self, tag):
        node = self.current
        while node.parent:
            if node.tag == tag:
                self.current = node.parent
                return
            node = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def normalized(content, source_path, source_url):
    # Display rustdoc's hidden wrapper lines as ordinary, copyable Rust.
    content = re.sub(r"```rust(?:,[^\n]*)?", "```rust", content)
    content = re.sub(r"^# (?=(?:async |fn |Ok\(|\}|let ))", "", content, flags=re.M)
    content = re.sub(r"# x-release-please-version|<!-- x-release-please-version -->", "", content)
    def link(match):
        target = match.group(2)
        if ":" in target or target.startswith("#"):
            return match.group(0)
        return f"[{match.group(1)}]({urljoin(source_url + source_path, target)})"
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, content)


def generate(source, wiki):
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=source, text=True).strip()
    manifest = (source / "Cargo.toml").read_text()
    version = re.search(r'^version = "([^"]+)"', manifest, re.M)[1]
    rust_version = re.search(r'^rust-version = "([^"]+)"', manifest, re.M)[1]
    source_url = f"https://github.com/djsydney04/prism/blob/{revision}/"
    copies = {
        "Repository-Overview": "README.md",
        "OpenAI-Guide": "crates/openai/README.md",
        "Gemini-Guide": "crates/gemini/README.md",
        "Groq-Guide": "crates/groq/README.md",
        "Core-Guide": "crates/core/README.md",
        "OpenAI-Coverage": "docs/openai.md",
        "Gemini-Coverage": "docs/gemini.md",
        "Groq-Coverage": "docs/groq.md",
        "Releasing": "RELEASING.md",
        "Release-Notes": "RELEASE_NOTES.md",
        "Changelog": "CHANGELOG.md",
        "Security": "SECURITY.md",
        "CI": ".github/CI.md",
    }
    for page, path in copies.items():
        intro = f"[Home](Home) · [Source]({source_url}{path})\n\n"
        (wiki / f"{page}.md").write_text(intro + normalized((source / path).read_text(), path, source_url))

    counts = {}
    for directory, title in [("prism_openai", "OpenAI"), ("prism_gemini", "Gemini"), ("prism_groq", "Groq"), ("prism_ai_core", "Core")]:
        items = []
        for path in sorted((source / "target/doc" / directory).rglob("*.html")):
            if not re.match(r"(?:struct|enum|type|fn|constant|trait)\.", path.name):
                continue
            tree = Tree(path.read_text()).root
            declaration = next(tree.find(lambda n: n.has_class("item-decl")), None)
            if declaration is None:
                continue  # Skip rustdoc redirect stubs for reexports.
            original_source = next(tree.find(lambda n: n.tag == "a" and n.has_class("src")
                and f"src/{directory}/" in n.attrs.get("href", "")), None)
            if original_source is None:
                continue  # Shared/dependency reexports belong in their original reference.
            source_location = original_source.attrs["href"].split(f"src/{directory}/", 1)[1]
            source_file, _, source_lines = source_location.partition("#")
            crate_directory = {"prism_ai_core": "core", "prism_openai": "openai", "prism_gemini": "gemini", "prism_groq": "groq"}[directory]
            item_url = source_url + f"crates/{crate_directory}/src/" + source_file.removesuffix(".html")
            if source_lines:
                item_url += "#L" + source_lines.split("-")[0]
            relative = path.relative_to(source / "target/doc" / directory)
            name = "::".join([*relative.parts[:-1], path.name.split(".")[1]])
            top = next(tree.find(lambda n: n.has_class("top-doc")), None)
            paragraph = next(top.find(lambda n: n.tag == "p"), None) if top else None
            description = " ".join(paragraph.text().split()) if paragraph else ""
            methods = []
            for section in tree.find(lambda n: n.tag == "section" and n.has_class("method")):
                header = next(section.find(lambda n: n.has_class("code-header")), None)
                if header is None or not header.text().startswith("pub "):
                    continue  # Exclude derived/blanket trait implementations.
                signature = header.text().replace("§", "").replace("where\n", "\nwhere\n").strip()
                doc = ""
                if section.parent.tag == "summary" and section.parent.parent.tag == "details":
                    block = next(section.parent.parent.find(lambda n: n.has_class("docblock")), None)
                    if block:
                        # First paragraph keeps the reference readable; full docs live in source.
                        paragraph = next(block.find(lambda n: n.tag == "p"), block)
                        doc = " ".join(paragraph.text().split())
                methods.append((section.attrs.get("id", "").removeprefix("method."), signature, doc))
            items.append((name, declaration.text(), description, methods, item_url))
        counts[title] = {"items": len(items), "methods": sum(len(item[3]) for item in items)}
        header = f"# {title} API reference\n\n[Home](Home) · [{title} guide]({title}-Guide) · [{title} types]({title}-Types)\n\n"
        header += f"Generated from Prism `{revision[:7]}`. Includes macro-generated methods and public inherent methods. Reexported shared transport types are documented in [Core API](Core-API). Signatures are Rust declarations, not runnable examples.\n\n"
        api = [header, "## Index\n\n"]
        for name, declaration, description, methods, item_url in items:
            if methods:
                api.append(f"- [{name}](#{name.lower().replace('::', '')}) — {len(methods)} method{'s' if len(methods) != 1 else ''}\n")
        api.append("\n")
        types = [f"# {title} types and fields\n\n[Home](Home) · [{title} methods]({title}-API)\n\nGenerated from Prism `{revision[:7]}`. Public fields, aliases, enum variants, and function declarations follow. Flattened `extra` maps retain provider fields beyond the typed schema. Types from reexported dependencies are documented by those dependencies.\n\n"]
        for name, declaration, description, methods, item_url in items:
            types.extend([f"## {name}\n\n[Source]({item_url})\n\n", f"```text\n{declaration}\n```\n\n"])
            if description:
                types.append(description + "\n\n")
            if methods:
                api.append(f"## {name}\n\n[Source]({item_url}) · [Fields and declaration]({title}-Types#{name.lower().replace('::', '')})\n\n")
                if description:
                    api.append(description + "\n\n")
                for method, signature, doc in methods:
                    api.append(f"### {name}::{method}\n\n```text\n{signature}\n```\n\n")
                    if doc:
                        api.append(doc + "\n\n")
        (wiki / f"{title}-API.md").write_text("".join(api))
        (wiki / f"{title}-Types.md").write_text("".join(types))

    examples = ["# Runnable examples\n\n[Home](Home) · [Getting started](Getting-Started)\n\nRun these from a checkout of [Prism](https://github.com/djsydney04/prism). Set the matching provider key first. These programs contact real provider APIs. Set model environment variables to IDs available to your account. Source is embedded below so every example can also be copied into a project.\n\n"]
    for provider in ["openai", "gemini", "groq"]:
        for path in sorted((source / f"crates/{provider}/examples").glob("*.rs")):
            examples.append(f"## {provider}: {path.stem}\n\n[Source]({source_url}{path.relative_to(source)})\n\n```sh\ncargo run -p prism-{provider} --example {path.stem}\n```\n\n```rust\n{path.read_text().rstrip()}\n```\n\n")
    (wiki / "Examples.md").write_text("".join(examples))
    (wiki / "Documentation-Version.md").write_text(f"# Documentation version\n\nWorkspace version: `{version}`. Required Rust: `{rust_version}+`.\n\nSource snapshot: [`{revision}`](https://github.com/djsydney04/prism/tree/{revision}). The source snapshot may include development changes after the last published package release.\n\nThe wiki combines usage guides, runnable examples, coverage matrices, generated method signatures and public type declarations. It covers the implementation at this source snapshot. Read the coverage pages for boundaries between typed support, generic resources, mock-tested contracts, and live provider availability.\n\nGenerated inventory (each item counted in its defining crate):\n\n| Crate | Public items | Public inherent methods |\n| --- | ---: | ---: |\n" + "".join(f"| {key} | {value['items']} | {value['methods']} |\n" for key, value in counts.items()) + "\nSee [Wiki maintenance](Wiki-Maintenance) to refresh these pages.\n")
    for page in wiki.glob("*.md"):
        page.write_text("\n".join(line.rstrip() for line in page.read_text().splitlines()).rstrip() + "\n")
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--skip-build", action="store_true")
    args = parser.parse_args()
    source = args.source.resolve()
    if not args.skip_build:
        environment = dict(os.environ)
        environment["PATH"] = str(Path.home() / ".cargo/bin") + os.pathsep + environment.get("PATH", "")
        subprocess.run(["cargo", "doc", "--workspace", "--no-deps", "--locked"], cwd=source, env=environment, check=True)
    print(generate(source, Path(__file__).resolve().parent.parent))
