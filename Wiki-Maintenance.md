# Wiki maintenance

[Home](Home) · [Documentation version](Documentation-Version)

The GitHub wiki is a separate Git repository from the SDK. Its Markdown, source-derived pages, examples, and regeneration tool are versioned together.

## Clone and edit

```sh
git clone git@github.com:djsydney04/prism.wiki.git
cd prism.wiki
```

Edit the task guides directly. Source-derived pages include provider guides, coverage matrices, API signatures/types, examples, release/CI/security documents, and the documentation snapshot. Edit the matching SDK source document first when changing a source-derived page, then regenerate.

## Refresh from a checkout

```sh
python3 tools/update.py /absolute/path/to/prism
python3 tools/verify.py
```

The updater builds Rust documentation with Cargo and extracts public item declarations and inherent methods, including macro-generated methods. Each item is documented in its defining crate; shared transport reexports are covered by the core reference. Dependency types remain documented by their own projects. Task guides are not overwritten.

Review generated diffs and ensure the source snapshot is pushed and appropriate for the documentation version. API declarations are formatted as `text`, because they are signatures rather than runnable Rust programs. Rust examples remain copyable code, with hidden rustdoc wrapper markers removed in copied guides.

## Verify examples

```sh
python3 tools/verify.py --compile /absolute/path/to/prism
```

This checks wiki links and compiles Rust snippets as rustdoc `no_run` examples in an isolated temporary package using the local SDK crates. It does not execute requests or need credentials. The package's generated metadata and build files are temporary. Run live provider examples separately when validating account-specific behavior.

## Publish updates

After reviewing the diff and validation output:

```sh
git add '*.md' tools
git commit -m "docs: refresh SDK wiki"
git push origin master
```

The initial wiki uses `master`; use the branch returned by `git branch --show-current` if GitHub changes it. GitHub renders these files as wiki pages; `_Sidebar.md` and `_Footer.md` supply navigation. A sidebar entry or relative page link must match the filename stem exactly.

## Initial publication checks

The October 20, 2026 documentation was built from source snapshot `3d09840`. All 74 Rust snippets compiled as `no_run` documentation tests, with no skipped or failed examples. Internal links and anchors resolved across 36 content pages and two navigation files. The generated reference contains 145 public items and 365 public inherent methods, counted once in each item's defining crate. Local Rust documentation generation also completed successfully. No credentialed provider requests were run for these checks.
