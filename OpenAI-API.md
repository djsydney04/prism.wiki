# OpenAI API reference

[Home](Home) · [OpenAI guide](OpenAI-Guide) · [OpenAI types](OpenAI-Types)

Generated from Prism `3d09840`. Includes macro-generated methods and public inherent methods. Reexported shared transport types are documented in [Core API](Core-API). Signatures are Rust declarations, not runnable examples.

## Index

- [Audio](#audio) — 11 methods
- [Chat](#chat) — 9 methods
- [Client](#client) — 42 methods
- [Embeddings](#embeddings) — 3 methods
- [Files](#files) — 7 methods
- [Images](#images) — 7 methods
- [Moderations](#moderations) — 2 methods
- [Responses](#responses) — 13 methods
- [types::BatchRequest](#typesbatchrequest) — 2 methods
- [types::ChatCompletionRequest](#typeschatcompletionrequest) — 2 methods
- [types::ChatMessage](#typeschatmessage) — 7 methods
- [types::EmbeddingRequest](#typesembeddingrequest) — 2 methods
- [types::FineTuningRequest](#typesfinetuningrequest) — 2 methods
- [types::ImageRequest](#typesimagerequest) — 2 methods
- [types::List](#typeslist) — 1 method
- [types::ModerationRequest](#typesmoderationrequest) — 2 methods
- [types::Response](#typesresponse) — 1 method
- [types::ResponseRequest](#typesresponserequest) — 2 methods
- [types::SpeechRequest](#typesspeechrequest) — 2 methods
- [webhooks::VerifiedWebhook](#webhooksverifiedwebhook) — 4 methods
- [webhooks::WebhookHeaders](#webhookswebhookheaders) — 1 method
- [webhooks::WebhookVerifier](#webhookswebhookverifier) — 6 methods

## Audio

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L41) · [Fields and declaration](OpenAI-Types#audio)

### Audio::resource

```text
pub fn resource(&self) -> Resource
```

Generic access to all operations and newly added parameters.

### Audio::speech

```text
pub async fn speech(&self, body: &SpeechRequest) -> Result<Vec<u8>>
```

Return speech bytes in the requested encoding.

### Audio::transcribe

```text
pub async fn transcribe(
    &self,
    filename: impl Into<String>,
    bytes: impl Into<Vec<u8>>,
    model: impl Into<String>,
) -> Result<Transcription>
```

### Audio::transcribe_form

```text
pub async fn transcribe_form(&self, form: Form) -> Result<Transcription>
```

For timestamps, languages, diarization, prompts, and other multipart fields. This method expects a JSON response; leave response_format unset or JSON.

### Audio::transcribe_bytes

```text
pub async fn transcribe_bytes(&self, form: Form) -> Result<Vec<u8>>
```

Text, SRT, VTT, or other non-JSON transcription formats.

### Audio::transcribe_stream

```text
pub async fn transcribe_stream(&self, form: Form) -> Result<EventStream>
```

The multipart form must include stream=true and a supported model.

### Audio::translate

```text
pub async fn translate(
    &self,
    filename: impl Into<String>,
    bytes: impl Into<Vec<u8>>,
    model: impl Into<String>,
) -> Result<Transcription>
```

### Audio::translate_form

```text
pub async fn translate_form(&self, form: Form) -> Result<Transcription>
```

Customize JSON translation requests with additional multipart fields.

### Audio::translate_bytes

```text
pub async fn translate_bytes(&self, form: Form) -> Result<Vec<u8>>
```

Text, SRT, VTT, or other non-JSON translation formats.

### Audio::voices

```text
pub fn voices(&self) -> Resource
```

Custom voices, voice consents, and future audio resources.

### Audio::voice_consents

```text
pub fn voice_consents(&self) -> Resource
```

## Chat

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L39) · [Fields and declaration](OpenAI-Types#chat)

### Chat::resource

```text
pub fn resource(&self) -> Resource
```

Generic access to all operations and newly added parameters.

### Chat::create

```text
pub async fn create(
    &self,
    body: &ChatCompletionRequest,
) -> Result<ChatCompletion>
```

### Chat::create_json

```text
pub async fn create_json<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<ChatCompletion>
```

### Chat::stream

```text
pub async fn stream<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<EventStream>
```

### Chat::retrieve

```text
pub async fn retrieve(&self, id: &str) -> Result<ChatCompletion>
```

### Chat::list

```text
pub async fn list(
    &self,
    query: &[(String, String)],
) -> Result<List<ChatCompletion>>
```

### Chat::update

```text
pub async fn update<B: Serialize + ?Sized>(
    &self,
    id: &str,
    body: &B,
) -> Result<ChatCompletion>
```

### Chat::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Chat::messages

```text
pub async fn messages(
    &self,
    id: &str,
    query: &[(String, String)],
) -> Result<List<Value>>
```

## Client

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/lib.rs#L37) · [Fields and declaration](OpenAI-Types#client)

Authenticated OpenAI REST client backed by the shared secure HTTP transport.

### Client::new

```text
pub fn new(api_key: impl Into<String>) -> Result<Self>
```

### Client::from_env

```text
pub fn from_env() -> Result<Self>
```

Read OPENAI_API_KEY; a missing or invalid credential is an error.

### Client::with_config

```text
pub fn with_config(config: Config) -> Result<Self>
```

Supply timeouts, headers, retry policy, and a custom API root via Config.

### Client::http

```text
pub fn http(&self) -> &Client
```

Low-level JSON, binary, multipart, raw HTTP, and streaming requests.

### Client::resource

```text
pub fn resource(&self, path: &str) -> Resource
```

Access any relative REST path. Encode dynamic IDs using Resource::child.

### Client::websocket

```text
pub async fn websocket(
    &self,
    path: &str,
    query: &[(String, String)],
) -> Result<WebSocketSession>
```

Connect to a documented WebSocket endpoint on the configured API origin. Dynamic path IDs should be encoded with Resource::child.

### Client::realtime_connect

```text
pub async fn realtime_connect(
    &self,
    model: impl Into<String>,
) -> Result<WebSocketSession>
```

Connect to the Realtime WebSocket API using any available model ID. Send and receive the documented JSON client/server events on the session.

### Client::live_connect

```text
pub async fn live_connect(
    &self,
    query: &[(String, String)],
) -> Result<WebSocketSession>
```

Connect to the Live primary WebSocket. The documented API takes no query parameters; pass an empty slice. Send session.start with a model and configuration, then wait for session.started before sending audio.

### Client::responses

```text
pub fn responses(&self) -> Responses<'_>
```

### Client::chat

```text
pub fn chat(&self) -> Chat<'_>
```

### Client::embeddings

```text
pub fn embeddings(&self) -> Embeddings<'_>
```

### Client::audio

```text
pub fn audio(&self) -> Audio<'_>
```

### Client::images

```text
pub fn images(&self) -> Images<'_>
```

### Client::files

```text
pub fn files(&self) -> Files<'_>
```

### Client::moderations

```text
pub fn moderations(&self) -> Moderations<'_>
```

### Client::models

```text
pub fn models(&self) -> Resource
```

Access the models REST resource. Use child() for IDs and nested resources.

### Client::conversations

```text
pub fn conversations(&self) -> Resource
```

Access the conversations REST resource. Use child() for IDs and nested resources.

### Client::batches

```text
pub fn batches(&self) -> Resource
```

Access the batches REST resource. Use child() for IDs and nested resources.

### Client::fine_tuning

```text
pub fn fine_tuning(&self) -> Resource
```

Access the fine_tuning REST resource. Use child() for IDs and nested resources.

### Client::fine_tuning_jobs

```text
pub fn fine_tuning_jobs(&self) -> Resource
```

Access the fine_tuning/jobs REST resource. Use child() for IDs and nested resources.

### Client::fine_tuning_checkpoints

```text
pub fn fine_tuning_checkpoints(&self) -> Resource
```

Access the fine_tuning/checkpoints REST resource. Use child() for IDs and nested resources.

### Client::graders

```text
pub fn graders(&self) -> Resource
```

Access the fine_tuning/alpha/graders REST resource. Use child() for IDs and nested resources.

### Client::vector_stores

```text
pub fn vector_stores(&self) -> Resource
```

Access the vector_stores REST resource. Use child() for IDs and nested resources.

### Client::evals

```text
pub fn evals(&self) -> Resource
```

Access the evals REST resource. Use child() for IDs and nested resources.

### Client::containers

```text
pub fn containers(&self) -> Resource
```

Access the containers REST resource. Use child() for IDs and nested resources.

### Client::uploads

```text
pub fn uploads(&self) -> Resource
```

Access the uploads REST resource. Use child() for IDs and nested resources.

### Client::realtime

```text
pub fn realtime(&self) -> Resource
```

Access the realtime REST resource. Use child() for IDs and nested resources.

### Client::organization

```text
pub fn organization(&self) -> Resource
```

Access the organization REST resource. Use child() for IDs and nested resources.

### Client::agents

```text
pub fn agents(&self) -> Resource
```

Access the agents REST resource. Use child() for IDs and nested resources.

### Client::vaults

```text
pub fn vaults(&self) -> Resource
```

Access the vaults REST resource. Use child() for IDs and nested resources.

### Client::skills

```text
pub fn skills(&self) -> Resource
```

Access the skills REST resource. Use child() for IDs and nested resources.

### Client::live

```text
pub fn live(&self) -> Resource
```

Access the live REST resource. Use child() for IDs and nested resources.

### Client::webhooks

```text
pub fn webhooks(&self) -> Resource
```

Access the webhook_endpoints REST resource. Use child() for IDs and nested resources.

### Client::webhook_event_types

```text
pub fn webhook_event_types(&self) -> Resource
```

Access the webhook_event_types REST resource. Use child() for IDs and nested resources.

### Client::decisions

```text
pub fn decisions(&self) -> Resource
```

Access the decisions REST resource. Use child() for IDs and nested resources.

### Client::videos

```text
pub fn videos(&self) -> Resource
```

Access the videos REST resource. Use child() for IDs and nested resources.

### Client::safety

```text
pub fn safety(&self) -> Resource
```

Access the safety REST resource. Use child() for IDs and nested resources.

### Client::content_provenance_checks

```text
pub fn content_provenance_checks(&self) -> Resource
```

Access the content_provenance_checks REST resource. Use child() for IDs and nested resources.

### Client::chatkit

```text
pub fn chatkit(&self) -> Resource
```

Access the chatkit REST resource. Use child() for IDs and nested resources.

### Client::completions

```text
pub fn completions(&self) -> Resource
```

Access the completions REST resource. Use child() for IDs and nested resources.

### Client::assistants

```text
pub fn assistants(&self) -> Resource
```

Access the assistants REST resource. Use child() for IDs and nested resources.

### Client::threads

```text
pub fn threads(&self) -> Resource
```

Access the threads REST resource. Use child() for IDs and nested resources.

## Embeddings

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L40) · [Fields and declaration](OpenAI-Types#embeddings)

### Embeddings::resource

```text
pub fn resource(&self) -> Resource
```

Generic access to all operations and newly added parameters.

### Embeddings::create

```text
pub async fn create(&self, body: &EmbeddingRequest) -> Result<EmbeddingResponse>
```

### Embeddings::create_json

```text
pub async fn create_json<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<EmbeddingResponse>
```

## Files

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L43) · [Fields and declaration](OpenAI-Types#files)

### Files::resource

```text
pub fn resource(&self) -> Resource
```

Generic access to all operations and newly added parameters.

### Files::upload

```text
pub async fn upload(
    &self,
    filename: impl Into<String>,
    bytes: impl Into<Vec<u8>>,
    purpose: impl Into<String>,
) -> Result<File>
```

Upload bytes with a caller-provided filename and a documented purpose.

### Files::upload_form

```text
pub async fn upload_form(&self, form: Form) -> Result<File>
```

### Files::retrieve

```text
pub async fn retrieve(&self, id: &str) -> Result<File>
```

### Files::list

```text
pub async fn list(&self, query: &[(String, String)]) -> Result<List<File>>
```

### Files::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Files::content

```text
pub async fn content(&self, id: &str) -> Result<Vec<u8>>
```

## Images

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L42) · [Fields and declaration](OpenAI-Types#images)

### Images::resource

```text
pub fn resource(&self) -> Resource
```

Generic access to all operations and newly added parameters.

### Images::generate

```text
pub async fn generate(&self, body: &ImageRequest) -> Result<ImageResponse>
```

### Images::stream

```text
pub async fn stream<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<EventStream>
```

### Images::edit_json

```text
pub async fn edit_json<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<ImageResponse>
```

Image edit requests may use file IDs, URLs, or base64 data in JSON.

### Images::edit

```text
pub async fn edit(&self, form: Form) -> Result<ImageResponse>
```

File image edits with additional fields, optional mask, and multiple images.

### Images::edit_stream

```text
pub async fn edit_stream(&self, form: Form) -> Result<EventStream>
```

The multipart form must include stream=true and a supported model.

### Images::variation

```text
pub async fn variation(&self, form: Form) -> Result<ImageResponse>
```

## Moderations

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L44) · [Fields and declaration](OpenAI-Types#moderations)

### Moderations::resource

```text
pub fn resource(&self) -> Resource
```

Generic access to all operations and newly added parameters.

### Moderations::create

```text
pub async fn create(
    &self,
    body: &ModerationRequest,
) -> Result<ModerationResponse>
```

## Responses

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L38) · [Fields and declaration](OpenAI-Types#responses)

### Responses::resource

```text
pub fn resource(&self) -> Resource
```

Generic access to all operations and newly added parameters.

### Responses::connect

```text
pub async fn connect(&self) -> Result<WebSocketSession>
```

Open a persistent Responses WebSocket. Send response.create events without the HTTP-only stream and background fields. Model events and new event types are available through the session’s JSON methods.

### Responses::create

```text
pub async fn create(&self, body: &ResponseRequest) -> Result<Response>
```

### Responses::create_json

```text
pub async fn create_json<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<Response>
```

Use any serializable request shape, preserving all documented parameters.

### Responses::stream

```text
pub async fn stream<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<EventStream>
```

Start server-sent events; forces stream: true regardless of extensions.

### Responses::retrieve

```text
pub async fn retrieve(&self, id: &str) -> Result<Response>
```

### Responses::retrieve_with_query

```text
pub async fn retrieve_with_query(
    &self,
    id: &str,
    query: &[(String, String)],
) -> Result<Response>
```

### Responses::retrieve_stream

```text
pub async fn retrieve_stream(
    &self,
    id: &str,
    query: &[(String, String)],
) -> Result<EventStream>
```

Resume/retrieve the event stream of a stored background response.

### Responses::delete

```text
pub async fn delete(&self, id: &str) -> Result<Value>
```

### Responses::cancel

```text
pub async fn cancel(&self, id: &str) -> Result<Response>
```

### Responses::compact

```text
pub async fn compact<B: Serialize + ?Sized>(&self, body: &B) -> Result<Value>
```

### Responses::count_input_tokens

```text
pub async fn count_input_tokens<B: Serialize + ?Sized>(
    &self,
    body: &B,
) -> Result<Value>
```

### Responses::input_items

```text
pub async fn input_items(
    &self,
    id: &str,
    query: &[(String, String)],
) -> Result<List<Value>>
```

## types::BatchRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L422) · [Fields and declaration](OpenAI-Types#typesbatchrequest)

Input to POST /batches.

### types::BatchRequest::new

```text
pub fn new(
    input_file_id: impl Into<String>,
    endpoint: impl Into<String>,
) -> Self
```

### types::BatchRequest::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## types::ChatCompletionRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L155) · [Fields and declaration](OpenAI-Types#typeschatcompletionrequest)

Input to POST /chat/completions. Streaming is chosen by the method.

### types::ChatCompletionRequest::new

```text
pub fn new(model: impl Into<String>, messages: Vec<ChatMessage>) -> Self
```

### types::ChatCompletionRequest::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## types::ChatMessage

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L108) · [Fields and declaration](OpenAI-Types#typeschatmessage)

A chat message with support for text, multimodal input, and tool calls.

### types::ChatMessage::new

```text
pub fn new(role: impl Into<String>, content: impl Into<Value>) -> Self
```

### types::ChatMessage::user

```text
pub fn user(content: impl Into<Value>) -> Self
```

### types::ChatMessage::system

```text
pub fn system(content: impl Into<Value>) -> Self
```

### types::ChatMessage::developer

```text
pub fn developer(content: impl Into<Value>) -> Self
```

### types::ChatMessage::assistant

```text
pub fn assistant(content: impl Into<Value>) -> Self
```

### types::ChatMessage::tool

```text
pub fn tool(call_id: impl Into<String>, content: impl Into<Value>) -> Self
```

### types::ChatMessage::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## types::EmbeddingRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L238) · [Fields and declaration](OpenAI-Types#typesembeddingrequest)

Input to embeddings. input may be strings or token arrays.

### types::EmbeddingRequest::new

```text
pub fn new(model: impl Into<String>, input: impl Into<Value>) -> Self
```

### types::EmbeddingRequest::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## types::FineTuningRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L443) · [Fields and declaration](OpenAI-Types#typesfinetuningrequest)

Input to fine-tuning jobs; methods and hyperparameters use extra.

### types::FineTuningRequest::new

```text
pub fn new(model: impl Into<String>, training_file: impl Into<String>) -> Self
```

### types::FineTuningRequest::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## types::ImageRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L329) · [Fields and declaration](OpenAI-Types#typesimagerequest)

### types::ImageRequest::new

```text
pub fn new(model: impl Into<String>, prompt: impl Into<String>) -> Self
```

### types::ImageRequest::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## types::List

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L390) · [Fields and declaration](OpenAI-Types#typeslist)

Cursor pages retain extra pagination fields and unknown item properties.

### types::List::next_after

```text
pub fn next_after(&self) -> Result<Option<&str>>
```

Cursor for the next page, or an error for a malformed paginated response.

## types::ModerationRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L467) · [Fields and declaration](OpenAI-Types#typesmoderationrequest)

### types::ModerationRequest::new

```text
pub fn new(input: impl Into<Value>) -> Self
```

### types::ModerationRequest::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## types::Response

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L68) · [Fields and declaration](OpenAI-Types#typesresponse)

Responses API result. Output items retain all tool and modality variants.

### types::Response::output_text

```text
pub fn output_text(&self) -> String
```

Concatenate text output in wire order, excluding tool calls and refusals.

## types::ResponseRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L30) · [Fields and declaration](OpenAI-Types#typesresponserequest)

Input to POST /responses.

### types::ResponseRequest::new

```text
pub fn new(model: impl Into<String>, input: impl Into<Value>) -> Self
```

Accepts a plain text input or any documented input item array.

### types::ResponseRequest::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## types::SpeechRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L289) · [Fields and declaration](OpenAI-Types#typesspeechrequest)

Text-to-speech input. Voice and format names are deliberately open strings.

### types::SpeechRequest::new

```text
pub fn new(
    model: impl Into<String>,
    input: impl Into<String>,
    voice: impl Into<Value>,
) -> Self
```

### types::SpeechRequest::with_extra

```text
pub fn with_extra(self, key: impl Into<String>, value: impl Into<Value>) -> Self
```

Add a documented property not represented by a dedicated field.

## webhooks::VerifiedWebhook

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/webhooks.rs#L125) · [Fields and declaration](OpenAI-Types#webhooksverifiedwebhook)

A verified raw webhook body and authenticated delivery metadata. This value can only be constructed by successful verification.

### webhooks::VerifiedWebhook::body

```text
pub fn body(&self) -> &'a [u8] ⓘ
```

### webhooks::VerifiedWebhook::id

```text
pub fn id(&self) -> &'a str
```

### webhooks::VerifiedWebhook::timestamp

```text
pub fn timestamp(&self) -> u64
```

### webhooks::VerifiedWebhook::json

```text
pub fn json<T: DeserializeOwned>(&self) -> WebhookResult<T>
```

Deserialize only after successful signature and timestamp verification.

## webhooks::WebhookHeaders

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/webhooks.rs#L82) · [Fields and declaration](OpenAI-Types#webhookswebhookheaders)

Required request header values. Preserve them exactly as received.

### webhooks::WebhookHeaders::from_headers

```text
pub fn from_headers(headers: &'a HeaderMap) -> WebhookResult<Self>
```

Read case-insensitive header names from a reqwest/http HeaderMap. Duplicate physical headers are rejected to avoid ambiguous inputs.

## webhooks::WebhookVerifier

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/webhooks.rs#L158) · [Fields and declaration](OpenAI-Types#webhookswebhookverifier)

Reusable verifier for one endpoint signing secret. Cloning preserves its configuration; Debug redacts the cryptographic key state.

### webhooks::WebhookVerifier::new

```text
pub fn new(secret: &str) -> WebhookResult<Self>
```

Decode a whsec_ signing secret using standard Base64. An absent prefix, empty signing key, or malformed encoding is rejected without echoing it.

### webhooks::WebhookVerifier::with_tolerance

```text
pub fn with_tolerance(self, tolerance: Duration) -> Self
```

Set the maximum age and permitted future clock skew, in whole seconds. A smaller window reduces replay exposure but requires synchronized clocks. This does not replace delivery-ID deduplication.

### webhooks::WebhookVerifier::verify

```text
pub fn verify<'a>(
    &self,
    body: &'a [u8],
    headers: WebhookHeaders<'a>,
) -> WebhookResult<VerifiedWebhook<'a>>
```

Verify the original body using the system’s current Unix timestamp.

### webhooks::WebhookVerifier::verify_at

```text
pub fn verify_at<'a>(
    &self,
    body: &'a [u8],
    headers: WebhookHeaders<'a>,
    now: u64,
) -> WebhookResult<VerifiedWebhook<'a>>
```

Verify using an explicit current Unix timestamp for deterministic servers and tests. The original timestamp string participates in the signature.

### webhooks::WebhookVerifier::unwrap

```text
pub fn unwrap<T: DeserializeOwned>(
    &self,
    body: &[u8],
    headers: WebhookHeaders<'_>,
) -> WebhookResult<T>
```

Verify first, then deserialize the authenticated JSON body.

### webhooks::WebhookVerifier::unwrap_at

```text
pub fn unwrap_at<T: DeserializeOwned>(
    &self,
    body: &[u8],
    headers: WebhookHeaders<'_>,
    now: u64,
) -> WebhookResult<T>
```

Verify and deserialize using a supplied current Unix timestamp.

