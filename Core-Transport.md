# Shared transport examples

[Home](Home) · [Configuration](Configuration) · [Core API](Core-API) · [Core types](Core-Types)

`prism-ai-core` supplies the pooled HTTP client, `Config`, `Error`, `Resource`, `Page<T>`, SSE events, raw responses, and WebSocket sessions used by every provider. Provider clients expose it as `http()` for OpenAI/Groq or `transport()` for Gemini. Add a direct core dependency when importing it yourself.

## JSON and custom Rust models

```rust
use prism_ai_core::{Client, Config, Method};
use serde::{Deserialize, Serialize};

#[derive(Serialize)]
struct JobInput { message: String }
#[derive(Deserialize)]
struct JobOutput { id: String }

async fn custom_api(key: &str) -> prism_ai_core::Result<()> {
    let http = Client::new(Config::new("https://api.example.com/v1/", key))?;
    let request = JobInput { message: "Hello".into() };
    let job: JobOutput = http.post("jobs", &request).await?;
    let resource = http.resource("jobs").child(&job.id);
    let _: JobOutput = http.get(resource.path(), &[]).await?;
    let _: prism_ai_core::Value = resource.request(
        Method::PATCH, &[], Some(&prism_ai_core::serde_json::json!({"label":"demo"})),
    ).await?;
    Ok(())
}
```

This example targets a hypothetical API to demonstrate transport types. It is not a provider endpoint. Custom serializers and deserializers can be used with generic provider resources in the same way. `get`, `post`, `patch`, `delete`, and `json` offer direct HTTP entry points; see the API reference for exact generics and return types.

## Raw bytes and headers

```rust
use prism_ai_core::{Client, Method};

async fn raw_request(http: &Client, path: &str) -> prism_ai_core::Result<()> {
    let response = http.raw(Method::GET, path, &[], &[], Vec::new()).await?;
    println!("status={}, content-type={:?}", response.status, response.headers.get("content-type"));
    println!("{} bytes", response.body.len());
    Ok(())
}
```

`RawResponse::json<T>()` decodes a buffered body. `bytes()` returns bytes directly; `multipart_bytes()` does the same for forms. For explicit media downloads, use `download()` and its redirect policy. All buffered outputs obey `max_response_bytes`.

## Generic SSE

```rust
use futures_util::StreamExt;
use prism_ai_core::{serde_json::json, Client, Method, Value};

async fn events(http: &Client, path: &str) -> prism_ai_core::Result<()> {
    let body = json!({"stream":true});
    let mut stream = http.stream(Method::POST, path, &[], Some(&body)).await?;
    while let Some(event) = stream.next().await {
        let envelope = event?;
        println!("event={:?}, id={:?}, retry={:?}", envelope.event, envelope.id, envelope.retry);
        let data: Value = envelope.json()?;
        println!("{data}");
    }
    Ok(())
}
```

The body must satisfy the selected endpoint's schema; `stream=true` alone is only an illustrative transport payload. SSE data is preserved even if it is not JSON; use `envelope.data` instead of `json()` for a non-JSON protocol. `multipart_stream()` supports form-based SSE endpoints. Drop a stream to close it.

## WebSockets and raw frames

```rust
use prism_ai_core::{serde_json::json, tungstenite::Message, Client, Value};

async fn socket(http: &Client, path: &str) -> prism_ai_core::Result<()> {
    let mut session = http.websocket(path, &[]).await?;
    session.send_json(&json!({"type":"YOUR_PROTOCOL_EVENT"})).await?;
    if let Some(value) = session.recv_json::<Value>().await? { println!("{value}"); }
    session.send_message(Message::Binary(vec![1, 2, 3].into())).await?;
    if let Some(message) = session.recv_message().await? { println!("{} bytes", message.len()); }
    session.close().await?;
    Ok(())
}
```

Use protocol-valid events and binary payloads for the chosen API. `split()` returns independent sender and receiver halves. `into_inner()` gives access to `WebSocketConnection`. Session methods retain bounds and diagnostic redaction; raw underlying sockets expose lower-level behavior and diagnostics. `websocket_with_key_query()` supports protocols requiring query credentials, while normal `websocket()` uses configured header authentication.

SDK sessions configure TLS with current bundled WebPKI roots. Direct use of the low-level `tokio_tungstenite` reexport needs an explicit TLS connector; see the complete [Core TLS guide](Core-Guide).
