# Core types and fields

[Home](Home) · [Core methods](Core-API)

Generated from Prism `3d09840`. Public fields, aliases, enum variants, and function declarations follow. Flattened `extra` maps retain provider fields beyond the typed schema. Types from reexported dependencies are documented by those dependencies.

## Error

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/error.rs#L8)

```text
pub enum Error {
    Config(String),
    Transport(Error),
    Serialization(Error),
    Api {
        status: u16,
        message: String,
        request_id: Option<String>,
        body: Value,
    },
    Protocol(String),
}
```

Transport, serialization, configuration, or provider failure.

## encode_segment

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/resource.rs#L5)

```text
pub fn encode_segment(id: &str) -> String
```

Encode one opaque path segment; IDs cannot inject query strings or subresources.

## Client

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/transport.rs#L16)

```text
pub struct Client { /* private fields */ }
```

Shared, connection-pooled, cloneable HTTP transport.

## Config

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/config.rs#L10)

```text
pub struct Config { /* private fields */ }
```

Transport settings. Debug output never includes headers or credentials.

## Page

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/resource.rs#L76)

```text
pub struct Page<T> {
    pub data: Vec<T>,
    pub has_more: bool,
    pub first_id: Option<String>,
    pub last_id: Option<String>,
    pub extra: Map<String, Value>,
}
```

OpenAI-style cursor page. Callers control iteration and can persist their cursor.

## RawResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/transport.rs#L29)

```text
pub struct RawResponse {
    pub status: u16,
    pub headers: HeaderMap,
    pub body: Vec<u8>,
}
```

Successful unparsed response for binary and resumable upload APIs.

## Resource

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/resource.rs#L16)

```text
pub struct Resource { /* private fields */ }
```

Owned, cloneable endpoint handle. Every operation uses the configured authenticated origin.

## SseEvent

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/sse.rs#L12)

```text
pub struct SseEvent {
    pub event: Option<String>,
    pub id: Option<String>,
    pub data: String,
    pub retry: Option<u64>,
}
```

A server-sent event. Unknown provider events are preserved verbatim.

## WebSocketReceiver

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/websocket.rs#L53)

```text
pub struct WebSocketReceiver { /* private fields */ }
```

Receiving half for concurrent input and output.

## WebSocketSender

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/websocket.rs#L40)

```text
pub struct WebSocketSender { /* private fields */ }
```

Sending half for concurrent input and output.

## WebSocketSession

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/websocket.rs#L27)

```text
pub struct WebSocketSession { /* private fields */ }
```

Authenticated WebSocket session with bounded frames and redacted diagnostics.

## EventStream

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/sse.rs#L8)

```text
pub type EventStream = Pin<Box<dyn Stream<Item = Result<SseEvent>> + Send>>;
```

A cancellable asynchronous SSE stream. Drop it to close the connection.

## Result

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/error.rs#L4)

```text
pub type Result<T> = Result<T, Error>;
```

A result returned by an SDK operation.

## WebSocketConnection

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/websocket.rs#L24)

```text
pub type WebSocketConnection = WebSocketStream<MaybeTlsStream<TcpStream>>;
```

Raw connection, for applications requiring the underlying stream/sink traits. Raw tungstenite diagnostics may contain payloads; avoid logging sensitive data.

