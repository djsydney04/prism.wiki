# Configuration and authentication

[Home](Home) · [Core API](Core-API) · [Core types](Core-Types)

Every provider offers `Client::new(key)`, `Client::from_env()`, and `Client::with_config(config)`. Construct clients once and clone them for concurrent requests. Configuration is immutable once the client is built.

## Defaults

| Setting | Default | Configure with |
| --- | --- | --- |
| Total HTTP request / SSE deadline | 120 seconds | `timeout(Duration)` |
| Connection establishment deadline | 15 seconds for HTTP | Transport default |
| Retries after initial attempt | 2; capped at 10 | `max_retries(u32)` |
| Buffered response limit | 64 MiB | `max_response_bytes(usize)` |
| SSE event / WebSocket message limit | 8 MiB | `max_event_bytes(usize)` |
| Ordinary HTTP redirects | Disabled | No redirect-following option |
| Media download redirects | At most 5; headers stripped after leaving origin | Explicit download methods |

Timeouts and byte limits must be positive. WebSocket handshakes use the configured timeout; ongoing session deadlines belong to the application.

## Configure an OpenAI client

```rust
use prism_openai::{Client, Config, BASE_URL};
use std::time::Duration;

fn configured_client() -> prism_openai::Result<Client> {
    let config = Config::from_env(BASE_URL, "OPENAI_API_KEY")?
        .timeout(Duration::from_secs(300))
        .max_retries(2)
        .max_response_bytes(128 * 1024 * 1024)
        .max_event_bytes(16 * 1024 * 1024)
        .header("OpenAI-Project", "YOUR_PROJECT_ID")?;
    Client::with_config(config)
}
```

Use dedicated API-key configuration for authentication; `header()` rejects `Authorization`, `Host`, and `x-goog-api-key` overrides. Gemini's `with_config()` selects `x-goog-api-key` authentication automatically. OpenAI and Groq default to Bearer authentication.

## Correct custom base URLs

| Provider | Example base for a trusted gateway | SDK appends |
| --- | --- | --- |
| OpenAI | `https://gateway.example/v1/` | Relative paths such as `responses` |
| Groq | `https://gateway.example/` | `openai/v1/...` or `v1/fine_tunings` |
| Gemini | `https://gateway.example` | Explicit origin-relative `/v1beta/...` paths |

Custom origins receive your configured credential. HTTPS is required except for loopback HTTP mock servers. Bases must not include embedded credentials, query strings, or fragments. The transport normalizes a trailing slash. Relative paths preserve a base prefix; leading `/` paths resolve from the origin root. In particular, Gemini's named methods do not preserve a gateway path prefix.

```rust
fn mock_client() -> prism_groq::Result<prism_groq::Client> {
    prism_groq::Client::with_config(prism_groq::Config::new(
        "http://127.0.0.1:8080/", "local-test-key",
    ))
}
```

## Gemini OAuth for REST

```rust
use prism_gemini::{Client, Config, DEFAULT_BASE_URL};

fn oauth_client() -> prism_gemini::Result<Client> {
    let config = Config::from_env(DEFAULT_BASE_URL, "GOOGLE_OAUTH_ACCESS_TOKEN")?
        .header("x-goog-user-project", "YOUR_QUOTA_PROJECT")?;
    Client::with_oauth_config(config)
}
```

Applications obtain and refresh OAuth tokens. OAuth clients support Gemini Developer API REST and reject Live's API-key query flow. These constructors do not add Vertex AI support. For ephemeral Live tokens, create a separate API-key-style client using the short-lived token as its credential, then call `live_connect_ephemeral()`.

## Retry and cancellation behavior

Only eligible GET/HEAD/OPTIONS requests retry transient transport failures or statuses 408, 409, 429, and 5xx. `Retry-After` delays are capped at 60 seconds per retry. Writes, multipart transfers, and SSE streams do not replay automatically. Check idempotency and provider state before adding an application retry around a write.

Drop an SSE stream to stop consuming it; this does not cancel a stored background response or batch. Call the provider's cancel method for those resources. WebSocket reconnection, replay, session resumption, and idle timeouts are application controlled.

## TLS and logging

SDK WebSockets use Rustls with bundled Mozilla roots. See the [Core guide](Core-Guide) for raw connections and explicit TLS connectors. Configuration debug output redacts credentials. Provider error bodies and raw frames may still contain application data. Gemini Live requires query credentials; avoid recording complete socket URLs in gateway logs.
