# Core API reference

[Home](Home) · [Core guide](Core-Guide) · [Core types](Core-Types)

Generated from Prism `3d09840`. Includes macro-generated methods and public inherent methods. Reexported shared transport types are documented in [Core API](Core-API). Signatures are Rust declarations, not runnable examples.

## Index

- [Error](#error) — 3 methods
- [Client](#client) — 16 methods
- [Config](#config) — 10 methods
- [Page](#page) — 1 method
- [RawResponse](#rawresponse) — 1 method
- [Resource](#resource) — 12 methods
- [SseEvent](#sseevent) — 1 method
- [WebSocketReceiver](#websocketreceiver) — 2 methods
- [WebSocketSender](#websocketsender) — 3 methods
- [WebSocketSession](#websocketsession) — 9 methods

## Error

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/error.rs#L8) · [Fields and declaration](Core-Types#error)

Transport, serialization, configuration, or provider failure.

### Error::status

```text
pub fn status(&self) -> Option<u16>
```

HTTP status for errors returned by the provider.

### Error::request_id

```text
pub fn request_id(&self) -> Option<&str>
```

Provider request ID, when supplied in response headers.

### Error::is_retryable

```text
pub fn is_retryable(&self) -> bool
```

Whether an idempotent operation may succeed after a delay.

## Client

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/transport.rs#L16) · [Fields and declaration](Core-Types#client)

Shared, connection-pooled, cloneable HTTP transport.

### Client::new

```text
pub fn new(config: Config) -> Result<Self>
```

### Client::resource

```text
pub fn resource(&self, path: impl Into<String>) -> Resource
```

### Client::json

```text
pub async fn json<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    method: Method,
    path: &str,
    query: &[(String, String)],
    body: Option<&B>,
) -> Result<T>
```

### Client::get

```text
pub async fn get<T: DeserializeOwned>(
    &self,
    path: &str,
    query: &[(String, String)],
) -> Result<T>
```

### Client::post

```text
pub async fn post<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    path: &str,
    body: &B,
) -> Result<T>
```

### Client::patch

```text
pub async fn patch<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    path: &str,
    body: &B,
) -> Result<T>
```

### Client::delete

```text
pub async fn delete<T: DeserializeOwned>(&self, path: &str) -> Result<T>
```

### Client::bytes

```text
pub async fn bytes(
    &self,
    method: Method,
    path: &str,
    query: &[(String, String)],
    body: Option<&Value>,
) -> Result<Vec<u8>>
```

### Client::stream

```text
pub async fn stream(
    &self,
    method: Method,
    path: &str,
    query: &[(String, String)],
    body: Option<&Value>,
) -> Result<EventStream>
```

### Client::multipart

```text
pub async fn multipart<T: DeserializeOwned>(
    &self,
    method: Method,
    path: &str,
    query: &[(String, String)],
    form: Form,
) -> Result<T>
```

### Client::multipart_bytes

```text
pub async fn multipart_bytes(
    &self,
    method: Method,
    path: &str,
    query: &[(String, String)],
    form: Form,
) -> Result<Vec<u8>>
```

### Client::multipart_stream

```text
pub async fn multipart_stream(
    &self,
    method: Method,
    path: &str,
    query: &[(String, String)],
    form: Form,
) -> Result<EventStream>
```

Multipart request with an SSE response, without retries or reconnection.

### Client::raw

```text
pub async fn raw(
    &self,
    method: Method,
    path: &str,
    query: &[(String, String)],
    headers: &[(String, String)],
    body: Vec<u8>,
) -> Result<RawResponse>
```

Send bytes to an API path or a same-origin resumable upload URL. Cross-origin upload URLs are rejected before credentials are attached.

### Client::download

```text
pub async fn download(&self, path: &str) -> Result<Vec<u8>>
```

Download media with at most five redirects. The initial URL must be on the configured origin. All custom/authentication headers are permanently removed once a redirect leaves that origin. Redirect URLs require HTTPS, except between loopback test servers. Bodies use the configured size limit.

### Client::websocket

```text
pub async fn websocket(
    &self,
    path: &str,
    query: &[(String, String)],
) -> Result<WebSocketSession>
```

Connect using the configured authentication header. HTTPS becomes WSS; loopback HTTP becomes WS. Cross-origin and redirect handshakes are rejected.

### Client::websocket_with_key_query

```text
pub async fn websocket_with_key_query(
    &self,
    path: &str,
    query: &[(String, String)],
    key_parameter: &str,
) -> Result<WebSocketSession>
```

Connect using an API-key query parameter where required by the provider. In this mode the key is omitted from authentication headers. Avoid logging URLs at proxies: unlike normal REST requests, this protocol requires a query key.

## Config

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/config.rs#L10) · [Fields and declaration](Core-Types#config)

Transport settings. Debug output never includes headers or credentials.

### Config::new

```text
pub fn new(base_url: impl AsRef<str>, api_key: impl Into<String>) -> Self
```

Configure a provider base URL and key. Validation happens before any request.

### Config::from_env

```text
pub fn from_env(base_url: impl AsRef<str>, env_var: &str) -> Result<Self>
```

Read a key from the named environment variable. No implicit dotenv loading.

### Config::base_url

```text
pub fn base_url(self, base_url: impl AsRef<str>) -> Result<Self>
```

Replace the base URL. HTTPS is required except for loopback test servers.

### Config::with_api_key_header

```text
pub fn with_api_key_header(self, name: &str) -> Result<Self>
```

Authenticate using a key header instead of Bearer authentication.

### Config::with_bearer_authentication

```text
pub fn with_bearer_authentication(self) -> Self
```

Authenticate with a caller-managed Bearer token instead of an API-key header. Token refresh is the calling application’s responsibility.

### Config::header

```text
pub fn header(self, name: &str, value: &str) -> Result<Self>
```

Add a default header such as OpenAI-Project. Authentication cannot be overridden.

### Config::timeout

```text
pub fn timeout(self, timeout: Duration) -> Self
```

Set the total request timeout (including streams).

### Config::max_retries

```text
pub fn max_retries(self, retries: u32) -> Self
```

Maximum retries after the initial attempt, only for GET/HEAD/OPTIONS.

### Config::max_response_bytes

```text
pub fn max_response_bytes(self, limit: usize) -> Self
```

Bound buffered response bodies (default 64 MiB).

### Config::max_event_bytes

```text
pub fn max_event_bytes(self, limit: usize) -> Self
```

Bound individual SSE events (default 8 MiB).

## Page

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/resource.rs#L76) · [Fields and declaration](Core-Types#page)

OpenAI-style cursor page. Callers control iteration and can persist their cursor.

### Page::next_after

```text
pub fn next_after(&self) -> Result<Option<&str>>
```

Return the next cursor, rejecting malformed pages to avoid endless loops.

## RawResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/transport.rs#L29) · [Fields and declaration](Core-Types#rawresponse)

Successful unparsed response for binary and resumable upload APIs.

### RawResponse::json

```text
pub fn json<T: DeserializeOwned>(&self) -> Result<T>
```

## Resource

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/resource.rs#L16) · [Fields and declaration](Core-Types#resource)

Owned, cloneable endpoint handle. Every operation uses the configured authenticated origin.

### Resource::path

```text
pub fn path(&self) -> &str
```

### Resource::child

```text
pub fn child(&self, id: &str) -> Self
```

### Resource::action

```text
pub fn action(&self, name: &str) -> Self
```

### Resource::get

```text
pub async fn get<T: DeserializeOwned>(
    &self,
    query: &[(String, String)],
) -> Result<T>
```

### Resource::list

```text
pub async fn list<T: DeserializeOwned>(
    &self,
    query: &[(String, String)],
) -> Result<T>
```

### Resource::create

```text
pub async fn create<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    body: &B,
) -> Result<T>
```

### Resource::update

```text
pub async fn update<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    body: &B,
) -> Result<T>
```

### Resource::patch

```text
pub async fn patch<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    body: &B,
) -> Result<T>
```

### Resource::delete

```text
pub async fn delete<T: DeserializeOwned>(&self) -> Result<T>
```

### Resource::request

```text
pub async fn request<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    method: Method,
    query: &[(String, String)],
    body: Option<&B>,
) -> Result<T>
```

### Resource::stream

```text
pub async fn stream(&self, body: &Value) -> Result<EventStream>
```

### Resource::multipart

```text
pub async fn multipart<T: DeserializeOwned>(&self, form: Form) -> Result<T>
```

## SseEvent

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/sse.rs#L12) · [Fields and declaration](Core-Types#sseevent)

A server-sent event. Unknown provider events are preserved verbatim.

### SseEvent::json

```text
pub fn json<T: DeserializeOwned>(&self) -> Result<T>
```

## WebSocketReceiver

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/websocket.rs#L53) · [Fields and declaration](Core-Types#websocketreceiver)

Receiving half for concurrent input and output.

### WebSocketReceiver::recv_message

```text
pub async fn recv_message(&mut self) -> Result<Option<Message>>
```

### WebSocketReceiver::recv_json

```text
pub async fn recv_json<T: DeserializeOwned>(&mut self) -> Result<Option<T>>
```

## WebSocketSender

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/websocket.rs#L40) · [Fields and declaration](Core-Types#websocketsender)

Sending half for concurrent input and output.

### WebSocketSender::send_json

```text
pub async fn send_json<B: Serialize + ?Sized>(&mut self, body: &B) -> Result<()>
```

### WebSocketSender::send_message

```text
pub async fn send_message(&mut self, message: Message) -> Result<()>
```

### WebSocketSender::close

```text
pub async fn close(&mut self) -> Result<()>
```

## WebSocketSession

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/core/src/websocket.rs#L27) · [Fields and declaration](Core-Types#websocketsession)

Authenticated WebSocket session with bounded frames and redacted diagnostics.

### WebSocketSession::send_json

```text
pub async fn send_json<B: Serialize + ?Sized>(&mut self, body: &B) -> Result<()>
```

### WebSocketSession::send_message

```text
pub async fn send_message(&mut self, message: Message) -> Result<()>
```

### WebSocketSession::send_text

```text
pub async fn send_text(&mut self, text: impl Into<String>) -> Result<()>
```

### WebSocketSession::send_binary

```text
pub async fn send_binary(&mut self, bytes: impl Into<Vec<u8>>) -> Result<()>
```

### WebSocketSession::recv_message

```text
pub async fn recv_message(&mut self) -> Result<Option<Message>>
```

Receive text, binary, or control messages. A close frame is returned once.

### WebSocketSession::recv_json

```text
pub async fn recv_json<T: DeserializeOwned>(&mut self) -> Result<Option<T>>
```

Decode text or binary JSON, skipping ping/pong controls. None means closed.

### WebSocketSession::close

```text
pub async fn close(&mut self) -> Result<()>
```

### WebSocketSession::split

```text
pub fn split(self) -> (WebSocketSender, WebSocketReceiver)
```

### WebSocketSession::into_inner

```text
pub fn into_inner(self) -> WebSocketConnection
```

Access the raw socket; low-level errors are no longer redacted by this SDK.

