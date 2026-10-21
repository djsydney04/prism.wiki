# Groq API reference

[Home](Home) · [Groq guide](Groq-Guide) · [Groq types](Groq-Types)

Generated from Prism `3d09840`. Includes macro-generated methods and public inherent methods. Reexported shared transport types are documented in [Core API](Core-API). Signatures are Rust declarations, not runnable examples.

## Index

- [Audio](#audio) — 5 methods
- [AudioRequest](#audiorequest) — 3 methods
- [BatchItem](#batchitem) — 1 method
- [BatchRequest](#batchrequest) — 1 method
- [Batches](#batches) — 4 methods
- [Chat](#chat) — 3 methods
- [ChatRequest](#chatrequest) — 1 method
- [Client](#client) — 12 methods
- [ContentPart](#contentpart) — 2 methods
- [Files](#files) — 7 methods
- [FineTunings](#finetunings) — 4 methods
- [Message](#message) — 5 methods
- [Models](#models) — 2 methods
- [Response](#response) — 1 method
- [ResponseFormat](#responseformat) — 2 methods
- [ResponseRequest](#responserequest) — 1 method
- [Responses](#responses) — 3 methods
- [SpeechRequest](#speechrequest) — 1 method
- [Tool](#tool) — 1 method

## Audio

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L261) · [Fields and declaration](Groq-Types#audio)

Audio endpoint collection.

### Audio::transcribe

```text
pub async fn transcribe(&self, request: AudioRequest) -> Result<Transcription>
```

Transcribe an uploaded file or a URL as JSON/verbose JSON. Set response_format to json or verbose_json; use Self::transcribe_bytes for text output.

### Audio::translate

```text
pub async fn translate(&self, request: AudioRequest) -> Result<Transcription>
```

Translate uploaded audio or a URL into English as JSON/verbose JSON.

### Audio::transcribe_bytes

```text
pub async fn transcribe_bytes(&self, request: AudioRequest) -> Result<Vec<u8>>
```

Transcribe and return raw response bytes (including text format).

### Audio::translate_bytes

```text
pub async fn translate_bytes(&self, request: AudioRequest) -> Result<Vec<u8>>
```

Translate and return raw response bytes (including text format).

### Audio::speech

```text
pub async fn speech(&self, request: &SpeechRequest) -> Result<Vec<u8>>
```

Generate audio bytes. Available formats and voices depend on the model.

## AudioRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L674) · [Fields and declaration](Groq-Types#audiorequest)

Multipart speech recognition parameters. This consumes its bytes on send.

### AudioRequest::file

```text
pub fn file(
    model: impl Into<String>,
    filename: impl Into<String>,
    bytes: Vec<u8>,
) -> Self
```

### AudioRequest::url

```text
pub fn url(model: impl Into<String>, url: impl Into<String>) -> Self
```

### AudioRequest::new

```text
pub fn new(model: impl Into<String>, source: AudioSource) -> Self
```

## BatchItem

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L646) · [Fields and declaration](Groq-Types#batchitem)

One JSONL input record for the batch endpoint.

### BatchItem::to_jsonl

```text
pub fn to_jsonl(&self) -> Result<String>
```

Serialize one record followed by a newline for a JSONL file.

## BatchRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L576) · [Fields and declaration](Groq-Types#batchrequest)

### BatchRequest::new

```text
pub fn new(
    input_file_id: impl Into<String>,
    endpoint: impl Into<String>,
) -> Self
```

## Batches

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L214) · [Fields and declaration](Groq-Types#batches)

Batch job resource.

### Batches::create

```text
pub async fn create(&self, request: &BatchRequest) -> Result<Batch>
```

Create an asynchronous inference batch from an uploaded JSONL file.

### Batches::retrieve

```text
pub async fn retrieve(&self, id: &str) -> Result<Batch>
```

Retrieve the latest state of a batch.

### Batches::list

```text
pub async fn list(&self, options: &ListOptions) -> Result<List<Batch>>
```

List batches, optionally continuing from after.

### Batches::cancel

```text
pub async fn cancel(&self, id: &str) -> Result<Batch>
```

Request cancellation of a batch.

## Chat

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L94) · [Fields and declaration](Groq-Types#chat)

Chat completions resource.

### Chat::create

```text
pub async fn create(&self, request: &ChatRequest) -> Result<ChatCompletion>
```

Create a completion. Forces non-streaming output regardless of stream.

### Chat::stream

```text
pub async fn stream(&self, request: &ChatRequest) -> Result<EventStream>
```

Start SSE output; forces stream=true on a copy of the request. Deserialize event data as ChatChunk. Tool-call arguments may arrive in partial JSON fragments and should be joined before parsing.

### Chat::create_with

```text
pub async fn create_with<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    body: &B,
) -> Result<T>
```

Send an arbitrary serializable body and deserialize the response.

## ChatRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L242) · [Fields and declaration](Groq-Types#chatrequest)

Typed chat request covering every top-level field in Groq’s API reference. Groq itself validates model-specific parameter support.

### ChatRequest::new

```text
pub fn new(model: impl Into<String>, messages: Vec<Message>) -> Self
```

## Client

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L30) · [Fields and declaration](Groq-Types#client)

Cloneable async Groq client backed by a shared HTTP connection pool.

### Client::new

```text
pub fn new(api_key: impl Into<String>) -> Result<Self>
```

Create a client with an explicit API key.

### Client::from_env

```text
pub fn from_env() -> Result<Self>
```

Read the API key from GROQ_API_KEY.

### Client::with_config

```text
pub fn with_config(config: Config) -> Result<Self>
```

Configure timeouts, retries, headers, and a custom API origin.

### Client::http

```text
pub fn http(&self) -> &HttpClient
```

Shared transport for advanced requests.

### Client::resource

```text
pub fn resource(&self, path: &str) -> Resource
```

Generic resource access relative to the configured base URL.

### Client::chat

```text
pub fn chat(&self) -> Chat<'_>
```

Chat completions, including tools, vision, and SSE streaming.

### Client::responses

```text
pub fn responses(&self) -> Responses<'_>
```

Responses beta endpoint.

### Client::audio

```text
pub fn audio(&self) -> Audio<'_>
```

Transcription, translation, and speech synthesis.

### Client::models

```text
pub fn models(&self) -> Models<'_>
```

Model discovery.

### Client::files

```text
pub fn files(&self) -> Files<'_>
```

Batch input and output files.

### Client::batches

```text
pub fn batches(&self) -> Batches<'_>
```

Asynchronous batch inference.

### Client::fine_tunings

```text
pub fn fine_tunings(&self) -> FineTunings<'_>
```

Fine tuning metadata management (closed beta; requires provider access).

## ContentPart

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L37) · [Fields and declaration](Groq-Types#contentpart)

Extensible multimodal chat content part.

### ContentPart::text

```text
pub fn text(text: impl Into<String>) -> Self
```

### ContentPart::image

```text
pub fn image(url: impl Into<String>) -> Self
```

Image URL or a data URI. The SDK does not fetch it locally.

## Files

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L161) · [Fields and declaration](Groq-Types#files)

Multipart file uploads and binary downloads.

### Files::upload

```text
pub async fn upload(
    &self,
    filename: impl Into<String>,
    bytes: Vec<u8>,
) -> Result<File>
```

Upload bytes with the provider’s batch purpose.

### Files::upload_for

```text
pub async fn upload_for(
    &self,
    filename: impl Into<String>,
    bytes: Vec<u8>,
    purpose: impl Into<String>,
) -> Result<File>
```

Upload with an explicit purpose for future-compatible API support.

### Files::list

```text
pub async fn list(&self) -> Result<List<File>>
```

List uploaded files.

### Files::list_with

```text
pub async fn list_with(&self, query: &[(String, String)]) -> Result<List<File>>
```

List files with optional query parameters supported by the service.

### Files::retrieve

```text
pub async fn retrieve(&self, id: &str) -> Result<File>
```

Retrieve metadata for an uploaded file.

### Files::delete

```text
pub async fn delete(&self, id: &str) -> Result<Deletion>
```

Delete an uploaded file.

### Files::content

```text
pub async fn content(&self, id: &str) -> Result<Vec<u8>>
```

Download the original bytes, including JSONL batch results.

## FineTunings

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L240) · [Fields and declaration](Groq-Types#finetunings)

Closed-beta fine tuning metadata resource.

### FineTunings::list

```text
pub async fn list(&self) -> Result<List<FineTuning>>
```

List previously uploaded fine tunes; provider beta access is required.

### FineTunings::create

```text
pub async fn create(
    &self,
    request: &FineTuningRequest,
) -> Result<FineTuningResponse>
```

Register a fine tuning from an uploaded file.

### FineTunings::retrieve

```text
pub async fn retrieve(&self, id: &str) -> Result<FineTuningResponse>
```

Retrieve a registered fine tuning.

### FineTunings::delete

```text
pub async fn delete(&self, id: &str) -> Result<Deletion>
```

Delete a registered fine tuning.

## Message

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L91) · [Fields and declaration](Groq-Types#message)

Conversation message. String roles also permit future provider additions.

### Message::new

```text
pub fn new(role: impl Into<String>, content: impl Into<Content>) -> Self
```

### Message::user

```text
pub fn user(content: impl Into<Content>) -> Self
```

### Message::system

```text
pub fn system(content: impl Into<Content>) -> Self
```

### Message::assistant

```text
pub fn assistant(content: impl Into<Content>) -> Self
```

### Message::tool

```text
pub fn tool(
    tool_call_id: impl Into<String>,
    content: impl Into<Content>,
) -> Self
```

## Models

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L148) · [Fields and declaration](Groq-Types#models)

Model discovery resource.

### Models::list

```text
pub async fn list(&self) -> Result<List<Model>>
```

List models currently available to the API key.

### Models::retrieve

```text
pub async fn retrieve(&self, id: &str) -> Result<Model>
```

Retrieve a model; slashes and reserved characters in IDs are encoded.

## Response

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L465) · [Fields and declaration](Groq-Types#response)

### Response::output_text

```text
pub fn output_text(&self) -> String
```

Join text content from output message items in server order.

## ResponseFormat

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L199) · [Fields and declaration](Groq-Types#responseformat)

Structured output configuration, supporting text, JSON mode, and JSON Schema.

### ResponseFormat::json_object

```text
pub fn json_object() -> Self
```

### ResponseFormat::json_schema

```text
pub fn json_schema(name: impl Into<String>, schema: Value, strict: bool) -> Self
```

## ResponseRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L418) · [Fields and declaration](Groq-Types#responserequest)

Responses beta request. Polymorphic inputs use JSON to retain every wire form.

### ResponseRequest::new

```text
pub fn new(model: impl Into<String>, input: impl Into<Value>) -> Self
```

## Responses

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L122) · [Fields and declaration](Groq-Types#responses)

Responses beta resource. Only create is documented by Groq.

### Responses::create

```text
pub async fn create(&self, request: &ResponseRequest) -> Result<Response>
```

Create a response with typed common fields and extensible output items.

### Responses::stream

```text
pub async fn stream(&self, request: &ResponseRequest) -> Result<EventStream>
```

Create a response as SSE events.

### Responses::create_with

```text
pub async fn create_with<B: Serialize + ?Sized, T: DeserializeOwned>(
    &self,
    body: &B,
) -> Result<T>
```

Send arbitrary JSON-compatible request and response types.

## SpeechRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L770) · [Fields and declaration](Groq-Types#speechrequest)

### SpeechRequest::new

```text
pub fn new(
    model: impl Into<String>,
    input: impl Into<String>,
    voice: impl Into<String>,
) -> Self
```

## Tool

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L175) · [Fields and declaration](Groq-Types#tool)

### Tool::function

```text
pub fn function(name: impl Into<String>, parameters: Value) -> Self
```

