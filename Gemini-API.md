# Gemini API reference

[Home](Home) · [Gemini guide](Gemini-Guide) · [Gemini types](Gemini-Types)

Generated from Prism `3d09840`. Includes macro-generated methods and public inherent methods. Reexported shared transport types are documented in [Core API](Core-API). Signatures are Rust declarations, not runnable examples.

## Index

- [Agents](#agents) — 4 methods
- [Batches](#batches) — 6 methods
- [CachedContents](#cachedcontents) — 5 methods
- [Client](#client) — 23 methods
- [Credentials](#credentials) — 5 methods
- [Environments](#environments) — 6 methods
- [FileSearchStores](#filesearchstores) — 11 methods
- [Files](#files) — 10 methods
- [Interactions](#interactions) — 6 methods
- [Models](#models) — 11 methods
- [Operations](#operations) — 1 method
- [Triggers](#triggers) — 7 methods
- [UploadSession](#uploadsession) — 2 methods
- [Voices](#voices) — 4 methods
- [Webhooks](#webhooks) — 7 methods
- [types::Content](#typescontent) — 2 methods
- [types::GenerateContentRequest](#typesgeneratecontentrequest) — 1 method
- [types::GenerateContentResponse](#typesgeneratecontentresponse) — 2 methods
- [types::Interaction](#typesinteraction) — 1 method
- [types::Part](#typespart) — 4 methods

## Agents

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L611) · [Fields and declaration](Gemini-Types#agents)

Managed agent resources.

### Agents::create

```text
pub async fn create<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### Agents::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### Agents::get

```text
pub async fn get(&self, id: &str) -> Result<Value>
```

### Agents::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

## Batches

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L160) · [Fields and declaration](Gemini-Types#batches)

Asynchronous batch lifecycle. Submission is on Models.

### Batches::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### Batches::get

```text
pub async fn get(&self, id: &str) -> Result<Operation>
```

### Batches::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Batches::cancel

```text
pub async fn cancel(&self, id: &str) -> Result<Value>
```

### Batches::update_generate_content

```text
pub async fn update_generate_content<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
    query: &[(String, String)],
) -> Result<GenerateContentBatch>
```

### Batches::update_embed_content

```text
pub async fn update_embed_content<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
    query: &[(String, String)],
) -> Result<EmbedContentBatch>
```

## CachedContents

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L121) · [Fields and declaration](Gemini-Types#cachedcontents)

Server-side cached content. Supply updateMask when updating expiration.

### CachedContents::create

```text
pub async fn create<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### CachedContents::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### CachedContents::get

```text
pub async fn get(&self, id: &str) -> Result<Value>
```

### CachedContents::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### CachedContents::update

```text
pub async fn update<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
    query: &[(String, String)],
) -> Result<Value>
```

## Client

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/lib.rs#L27) · [Fields and declaration](Gemini-Types#client)

A cheaply cloneable Gemini client. REST keys use x-goog-api-key headers; Gemini Live requires query authentication for its WebSocket protocol.

### Client::new

```text
pub fn new(api_key: impl Into<String>) -> Result<Self>
```

### Client::from_env

```text
pub fn from_env() -> Result<Self>
```

Read GEMINI_API_KEY. REST authentication uses a header; Live uses a query key.

### Client::with_config

```text
pub fn with_config(config: Config) -> Result<Self>
```

Override transport settings and the service origin (for example, a mock server).

### Client::with_oauth_token

```text
pub fn with_oauth_token(access_token: impl Into<String>) -> Result<Self>
```

Use a caller-managed OAuth access token for REST requests. The application obtains and refreshes tokens and supplies any required quota-project header. This constructor does not enable Vertex AI or Live query-token authentication.

### Client::with_oauth_config

```text
pub fn with_oauth_config(config: Config) -> Result<Self>
```

Configure caller-managed OAuth bearer authentication, overriding key-header selection. Use Config::header("x-goog-user-project", project) if required.

### Client::models

```text
pub fn models(&self) -> Models<'_>
```

### Client::files

```text
pub fn files(&self) -> Files<'_>
```

### Client::cached_contents

```text
pub fn cached_contents(&self) -> CachedContents<'_>
```

### Client::batches

```text
pub fn batches(&self) -> Batches<'_>
```

### Client::file_search_stores

```text
pub fn file_search_stores(&self) -> FileSearchStores<'_>
```

### Client::interactions

```text
pub fn interactions(&self) -> Interactions<'_>
```

### Client::operations

```text
pub fn operations(&self) -> Operations<'_>
```

### Client::agents

```text
pub fn agents(&self) -> Agents<'_>
```

### Client::webhooks

```text
pub fn webhooks(&self) -> Webhooks<'_>
```

### Client::triggers

```text
pub fn triggers(&self) -> Triggers<'_>
```

### Client::environments

```text
pub fn environments(&self) -> Environments<'_>
```

### Client::voices

```text
pub fn voices(&self) -> Voices<'_>
```

### Client::credentials

```text
pub fn credentials(&self) -> Credentials<'_>
```

### Client::create_auth_token

```text
pub async fn create_auth_token<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<Value>
```

Create a short-lived token for a constrained Live WebSocket session.

### Client::live_connect

```text
pub async fn live_connect<B: Serialize + ?Sized>(
    &self,
    setup: &B,
) -> Result<WebSocketSession>
```

Open a Gemini Live socket and send {"setup": setup} as its first message. Wait for setupComplete before sending client content or realtime input. Gemini’s WebSocket protocol requires the configured API key in the URL query.

### Client::live_connect_ephemeral

```text
pub async fn live_connect_ephemeral<B: Serialize + ?Sized>(
    &self,
    setup: &B,
) -> Result<WebSocketSession>
```

Use a short-lived token as the configured credential and connect to the constrained Live endpoint with access_token query authentication.

### Client::resource

```text
pub fn resource(&self, path: &str) -> Resource
```

Escape hatch for new/legacy REST resources; the transport validates paths. Example: client.resource("/v1beta/tunedModels").

### Client::transport

```text
pub fn transport(&self) -> &Client
```

Access the shared transport for custom JSON, SSE, and byte requests.

## Credentials

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L628) · [Fields and declaration](Gemini-Types#credentials)

Provider-managed credential resources.

### Credentials::create

```text
pub async fn create<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### Credentials::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### Credentials::get

```text
pub async fn get(&self, id: &str) -> Result<Value>
```

### Credentials::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Credentials::update

```text
pub async fn update<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
    query: &[(String, String)],
) -> Result<Value>
```

## Environments

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L622) · [Fields and declaration](Gemini-Types#environments)

Managed agent environment resources and workspace files.

### Environments::create

```text
pub async fn create<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### Environments::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### Environments::get

```text
pub async fn get(&self, id: &str) -> Result<Value>
```

### Environments::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Environments::files

```text
pub async fn files(
    &self,
    environment: &str,
    file_path: &str,
    query: &[(String, String)],
) -> Result<Value>
```

### Environments::start_file_upload

```text
pub async fn start_file_upload(
    &self,
    environment: &str,
    file_path: &str,
    mime_type: &str,
    length: u64,
) -> Result<UploadSession>
```

Start a resumable workspace-file upload. Use files().upload_chunk to transfer.

## FileSearchStores

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L418) · [Fields and declaration](Gemini-Types#filesearchstores)

File search stores, documents, imports, and resumable document upload.

### FileSearchStores::create

```text
pub async fn create<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### FileSearchStores::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### FileSearchStores::get

```text
pub async fn get(&self, id: &str) -> Result<Value>
```

### FileSearchStores::delete

```text
pub async fn delete(&self, id: &str, force: bool) -> Result<Value>
```

### FileSearchStores::import_file

```text
pub async fn import_file<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<Operation>
```

### FileSearchStores::list_documents

```text
pub async fn list_documents(
    &self,
    store: &str,
    query: &[(String, String)],
) -> Result<Value>
```

### FileSearchStores::get_document

```text
pub async fn get_document(&self, document_name: &str) -> Result<Value>
```

### FileSearchStores::delete_document

```text
pub async fn delete_document(
    &self,
    document_name: &str,
    force: bool,
) -> Result<Value>
```

### FileSearchStores::start_upload

```text
pub async fn start_upload(
    &self,
    store: &str,
    metadata: &Value,
    mime_type: &str,
    length: u64,
) -> Result<UploadSession>
```

### FileSearchStores::upload_chunk

```text
pub async fn upload_chunk(
    &self,
    session: &UploadSession,
    offset: u64,
    bytes: Vec<u8>,
    finalize: bool,
) -> Result<RawResponse>
```

### FileSearchStores::upload

```text
pub async fn upload(
    &self,
    store: &str,
    metadata: &Value,
    mime_type: &str,
    bytes: Vec<u8>,
) -> Result<Operation>
```

## Files

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L328) · [Fields and declaration](Gemini-Types#files)

Files, resumable media upload, generated-media download, and GCS registration.

### Files::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<FilesResponse>
```

### Files::get

```text
pub async fn get(&self, id: &str) -> Result<File>
```

### Files::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Files::register

```text
pub async fn register<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<FilesResponse>
```

### Files::start_upload

```text
pub async fn start_upload(
    &self,
    metadata: &Value,
    mime_type: &str,
    length: u64,
) -> Result<UploadSession>
```

metadata is the outer object, for example {"file":{"displayName":"Notes"}}.

### Files::upload_chunk

```text
pub async fn upload_chunk(
    &self,
    session: &UploadSession,
    offset: u64,
    bytes: Vec<u8>,
    finalize: bool,
) -> Result<RawResponse>
```

Send a chunk. Finalized responses decode as UploadFileResponse.

### Files::query_upload

```text
pub async fn query_upload(&self, session: &UploadSession) -> Result<RawResponse>
```

Query committed offset after an interrupted transfer; inspect response headers.

### Files::cancel_upload

```text
pub async fn cancel_upload(
    &self,
    session: &UploadSession,
) -> Result<RawResponse>
```

### Files::upload

```text
pub async fn upload(
    &self,
    metadata: &Value,
    mime_type: &str,
    bytes: Vec<u8>,
) -> Result<UploadFileResponse>
```

Upload in one resumable transfer. Bytes stay in memory; chunk large files manually.

### Files::download

```text
pub async fn download(&self, download_uri: &str) -> Result<Vec<u8>>
```

Download a provider-returned media URI. The initial URI must use the configured origin; cross-origin redirects permanently drop API keys and custom headers. User-uploaded files are generally not downloadable; generated media may be.

## Interactions

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L524) · [Fields and declaration](Gemini-Types#interactions)

Stateful interactions, background work, and SSE creation/resumption.

### Interactions::create

```text
pub async fn create<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<Interaction>
```

### Interactions::get

```text
pub async fn get(
    &self,
    id: &str,
    query: &[(String, String)],
) -> Result<Interaction>
```

### Interactions::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Interactions::cancel

```text
pub async fn cancel(&self, id: &str) -> Result<Interaction>
```

### Interactions::stream

```text
pub async fn stream<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<EventStream>
```

Adds stream: true to an object body and yields the provider’s SSE events.

### Interactions::resume_stream

```text
pub async fn resume_stream(
    &self,
    id: &str,
    query: &[(String, String)],
) -> Result<EventStream>
```

Resume an interaction’s event stream. Supply last_event_id in query if needed.

## Models

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L5) · [Fields and declaration](Gemini-Types#models)

Model inference, embeddings, token counting, batch submission, and prediction.

### Models::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<ModelsResponse>
```

### Models::get

```text
pub async fn get(&self, id: &str) -> Result<Model>
```

### Models::generate_content

```text
pub async fn generate_content<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<GenerateContentResponse>
```

### Models::stream_generate_content

```text
pub async fn stream_generate_content<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<EventStream>
```

SSE chunks decode as GenerateContentResponse using SseEvent::json.

### Models::count_tokens

```text
pub async fn count_tokens<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<CountTokensResponse>
```

### Models::embed_content

```text
pub async fn embed_content<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<EmbedContentResponse>
```

### Models::batch_embed_contents

```text
pub async fn batch_embed_contents<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<BatchEmbedContentsResponse>
```

### Models::batch_generate_content

```text
pub async fn batch_generate_content<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<Operation>
```

### Models::async_batch_embed_content

```text
pub async fn async_batch_embed_content<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<Operation>
```

### Models::predict

```text
pub async fn predict<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<Value>
```

Specialized models, for example image generation.

### Models::predict_long_running

```text
pub async fn predict_long_running<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<Operation>
```

Specialized asynchronous generation, for example video generation.

## Operations

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L224) · [Fields and declaration](Gemini-Types#operations)

Poll operation names returned by generation, batches, and file search uploads.

### Operations::get

```text
pub async fn get(&self, operation_name: &str) -> Result<Operation>
```

## Triggers

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L617) · [Fields and declaration](Gemini-Types#triggers)

Scheduled agent triggers and executions.

### Triggers::create

```text
pub async fn create<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### Triggers::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### Triggers::get

```text
pub async fn get(&self, id: &str) -> Result<Value>
```

### Triggers::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Triggers::update

```text
pub async fn update<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
    query: &[(String, String)],
) -> Result<Value>
```

### Triggers::run

```text
pub async fn run<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<Value>
```

### Triggers::executions

```text
pub async fn executions(
    &self,
    id: &str,
    query: &[(String, String)],
) -> Result<Value>
```

## UploadSession

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L244) · [Fields and declaration](Gemini-Types#uploadsession)

A resumable session URL. Treat it as a secret. Debug output omits the URL.

### UploadSession::url

```text
pub fn url(&self) -> &str
```

Persist only in secure storage if resuming after a process restart.

### UploadSession::from_url

```text
pub fn from_url(url: impl Into<String>) -> Self
```

Restored URLs are validated against the configured origin on every request.

## Voices

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L627) · [Fields and declaration](Gemini-Types#voices)

Custom and prebuilt voice resources.

### Voices::create

```text
pub async fn create<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### Voices::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### Voices::get

```text
pub async fn get(&self, id: &str) -> Result<Value>
```

### Voices::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

## Webhooks

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L612) · [Fields and declaration](Gemini-Types#webhooks)

Webhook registration and lifecycle. No signature verification helper is included.

### Webhooks::create

```text
pub async fn create<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### Webhooks::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<Value>
```

### Webhooks::get

```text
pub async fn get(&self, id: &str) -> Result<Value>
```

### Webhooks::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Webhooks::update

```text
pub async fn update<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
    query: &[(String, String)],
) -> Result<Value>
```

### Webhooks::ping

```text
pub async fn ping(&self, id: &str) -> Result<Value>
```

### Webhooks::rotate_signing_secret

```text
pub async fn rotate_signing_secret(&self, id: &str) -> Result<Value>
```

## types::Content

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L11) · [Fields and declaration](Gemini-Types#typescontent)

A conversation turn containing text, media, or tool parts.

### types::Content::user

```text
pub fn user(text: impl Into<String>) -> Self
```

Make a user turn with a single text part.

### types::Content::model

```text
pub fn model(text: impl Into<String>) -> Self
```

Make a model turn with a single text part.

## types::GenerateContentRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L189) · [Fields and declaration](Gemini-Types#typesgeneratecontentrequest)

A generateContent request. model belongs in the method argument.

### types::GenerateContentRequest::text

```text
pub fn text(text: impl Into<String>) -> Self
```

## types::GenerateContentResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L218) · [Fields and declaration](Gemini-Types#typesgeneratecontentresponse)

### types::GenerateContentResponse::text

```text
pub fn text(&self) -> String
```

Text from the first candidate, excluding explicitly marked thought parts.

### types::GenerateContentResponse::function_calls

```text
pub fn function_calls(&self) -> impl Iterator<Item = &FunctionCall>
```

Function calls from the first candidate. The SDK never executes them.

## types::Interaction

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L531) · [Fields and declaration](Gemini-Types#typesinteraction)

### types::Interaction::text

```text
pub fn text(&self) -> String
```

Concatenate text in model-output steps, preserving other steps in steps.

## types::Part

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L43) · [Fields and declaration](Gemini-Types#typespart)

One content part. The API generally expects one payload field per part.

### types::Part::text

```text
pub fn text(text: impl Into<String>) -> Self
```

### types::Part::inline

```text
pub fn inline(mime_type: impl Into<String>, data: impl Into<String>) -> Self
```

Inline media; data must already be base64 encoded.

### types::Part::file

```text
pub fn file(mime_type: impl Into<String>, file_uri: impl Into<String>) -> Self
```

Media previously uploaded through the Files API.

### types::Part::function_response

```text
pub fn function_response(name: impl Into<String>, response: Value) -> Self
```

Supply a tool result. Calling the tool itself is the application’s job.

