# Testing and contributing

[Home](Home) · [CI behavior](CI) · [Releasing](Releasing)

## Local verification

From a Prism checkout:

```sh
cargo fmt --all --check
cargo test --workspace --all-targets --locked
cargo test --workspace --doc --locked
cargo clippy --workspace --all-targets --locked -- -D warnings
cargo doc --workspace --no-deps --locked
python3 scripts/verify-packages.py
cargo audit --deny warnings
```

The generated local Rust reference starts at `target/doc/prism_openai/index.html`, `prism_gemini/index.html`, `prism_groq/index.html`, or `prism_ai_core/index.html`. Wiki [API pages](Documentation-Version) include public methods and fields for browsing without a local build.

Provider-focused checks:

```sh
cargo test -p prism-openai --all-targets --locked
cargo test -p prism-gemini --all-targets --locked
cargo test -p prism-groq --all-targets --locked
cargo test -p prism-ai-core --all-targets --locked
```

Offline tests exercise local HTTP/WebSocket servers, routing, serialization, authentication, SSE, multipart content, pagination, extensions, errors, retry policies, path validation, and bounds. They require no provider credentials. They do not establish live provider conformance or beta/account access.

## Opt-in live tests and examples

Set the matching provider API key and model environment variable, then run a chosen example or ignored live test:

```sh
cargo run -p prism-openai --example responses
cargo run -p prism-gemini --example generate
cargo run -p prism-groq --example chat
cargo test -p prism-openai --test live -- --ignored
```

These commands contact provider APIs and may incur usage charges. Review the [examples](Examples) and each live test before choosing account permissions or inputs.

## Change guidelines

Follow existing typed request/response conventions. Preserve provider additions through extension maps, use arbitrary model strings, encode dynamic path IDs, and keep tests deterministic. Add a protocol or contract test when changing request behavior. Update the relevant usage guide and coverage matrix for new methods or limitations. Use conventional commit and PR titles.

CI selects affected jobs and enforces them through `CI required`; [CI](CI) explains the selection rules. A release uses the complete source checks and verified package archives. The four crates share one workspace version.
