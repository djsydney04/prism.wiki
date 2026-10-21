# Errors and troubleshooting

[Home](Home) · [Configuration](Configuration) · [Core types](Core-Types)

All providers reexport the shared `Error` and `Result<T>`. OpenAI webhook verification has its own `WebhookError` and `WebhookResult<T>`.

| Error | Meaning | First check |
| --- | --- | --- |
| `Config` | Missing key, invalid origin/header/path, or invalid limits | Environment variables, base URL, dynamic IDs |
| `Transport` | HTTP connection, TLS, or timeout failure | Connectivity, trust roots, timeout |
| `Serialization` | Request serialization or response JSON mismatch | Chosen response type, format, and provider output |
| `Api` | Provider returned a non-success status | Status, request ID, message, original body |
| `Protocol` | Stream/frame limits, invalid protocol data, or session failure | Response bounds, frame type, session startup |

## Handle provider errors

```rust
use prism_openai::{Client, Error, ResponseRequest};

async fn generate(client: &Client, model: &str) -> prism_openai::Result<()> {
    match client.responses().create(&ResponseRequest::new(model, "Hello")).await {
        Ok(response) => println!("{}", response.output_text()),
        Err(Error::Api { status, request_id, message, .. }) => {
            eprintln!("provider status={status}, request_id={request_id:?}, message={message}");
        }
        Err(error) => return Err(error),
    }
    Ok(())
}
```

Provider error bodies/messages may include submitted data. Log only what your application can safely retain. `error.status()`, `request_id()`, and `is_retryable()` are useful for routing diagnostics. `is_retryable()` identifies a potentially transient cause; it is not authorization to replay a write.

## Common problems

| Symptom | Resolution |
| --- | --- |
| `*_API_KEY is not set` | Export the exact provider variable in the process running your app. `.env` files are not loaded automatically. |
| HTTP 401/403 | Check key, project, permissions, enabled features, and any Admin API requirements. |
| HTTP 404 through a proxy | Check the provider's base-prefix rule. Groq expects an origin; OpenAI defaults to `/v1/`; Gemini named methods use origin-relative paths. |
| Model is unavailable | Supply an account-enabled model ID; Prism does not validate a static model catalog. |
| HTTP 429 or 5xx after a write | Apply an application retry policy only after considering duplicate operations and provider state. Writes do not retry automatically. |
| Long SSE stream times out | Increase `Config::timeout`; it covers the complete HTTP stream. |
| Size limit exceeded | Raise `max_response_bytes` for buffered output or `max_event_bytes` for individual SSE/WebSocket messages. Keep limits finite. |
| Expected JSON but received text/audio | Use bytes variants and select a matching response format. |
| Successful deletion fails deserialization | Decode a generic empty response as `Value` or `Option<T>` rather than a required object. |
| Gemini resource name rejected | Pass an opaque ID or the documented collection-qualified name. Nested documents/operations need valid full names. |
| Gemini resumable upload cannot continue | Query the committed offset, restore the same session, and continue at the returned byte count. |
| Gemini uploaded media fails generation | Poll metadata until processing reaches the provider's usable state. |
| Gemini Live rejects OAuth client | Use a dedicated API-key or ephemeral-token client for Live. |
| Socket opens but no output arrives | Follow startup ordering, inspect error events, and set an application read deadline. |
| Raw WSS call has no TLS roots | Supply an explicit TLS connector or use SDK session methods; see [Core guide](Core-Guide). |
| Tool arguments are invalid JSON during streaming | Accumulate fragments by call/output index and parse only when complete. |
| Empty `output_text()` / `text()` | Inspect all output items/candidates: tools, refusals, non-text content, or incomplete results may have no plain text. |

## Report a reproducible issue

Include the Prism version, Rust version, provider method, safe request shape, status and request ID if available, and a minimal reproducer. Redact credentials, private prompts, signed upload URLs, and sensitive response contents. Mock-server reproductions are useful because maintainers can run them without credentials. For security concerns, follow the [Security policy](Security).
