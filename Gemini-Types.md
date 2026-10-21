# Gemini types and fields

[Home](Home) · [Gemini methods](Gemini-API)

Generated from Prism `3d09840`. Public fields, aliases, enum variants, and function declarations follow. Flattened `extra` maps retain provider fields beyond the typed schema. Types from reexported dependencies are documented by those dependencies.

## DEFAULT_BASE_URL

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/lib.rs#L16)

```text
pub const DEFAULT_BASE_URL: &str = "https://generativelanguage.googleapis.com";
```

Default service origin. Endpoints use explicit /v1beta/ paths.

## Agents

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L611)

```text
pub struct Agents<'a>(/* private fields */);
```

Managed agent resources.

## Batches

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L160)

```text
pub struct Batches<'a>(/* private fields */);
```

Asynchronous batch lifecycle. Submission is on Models.

## CachedContents

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L121)

```text
pub struct CachedContents<'a>(/* private fields */);
```

Server-side cached content. Supply updateMask when updating expiration.

## Client

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/lib.rs#L27)

```text
pub struct Client { /* private fields */ }
```

A cheaply cloneable Gemini client. REST keys use x-goog-api-key headers; Gemini Live requires query authentication for its WebSocket protocol.

## Credentials

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L628)

```text
pub struct Credentials<'a>(/* private fields */);
```

Provider-managed credential resources.

## Environments

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L622)

```text
pub struct Environments<'a>(/* private fields */);
```

Managed agent environment resources and workspace files.

## FileSearchStores

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L418)

```text
pub struct FileSearchStores<'a>(/* private fields */);
```

File search stores, documents, imports, and resumable document upload.

## Files

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L328)

```text
pub struct Files<'a>(/* private fields */);
```

Files, resumable media upload, generated-media download, and GCS registration.

## Interactions

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L524)

```text
pub struct Interactions<'a>(/* private fields */);
```

Stateful interactions, background work, and SSE creation/resumption.

## Models

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L5)

```text
pub struct Models<'a>(/* private fields */);
```

Model inference, embeddings, token counting, batch submission, and prediction.

## Operations

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L224)

```text
pub struct Operations<'a>(/* private fields */);
```

Poll operation names returned by generation, batches, and file search uploads.

## Triggers

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L617)

```text
pub struct Triggers<'a>(/* private fields */);
```

Scheduled agent triggers and executions.

## UploadSession

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L244)

```text
pub struct UploadSession { /* private fields */ }
```

A resumable session URL. Treat it as a secret. Debug output omits the URL.

## Voices

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L627)

```text
pub struct Voices<'a>(/* private fields */);
```

Custom and prebuilt voice resources.

## Webhooks

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/resources.rs#L612)

```text
pub struct Webhooks<'a>(/* private fields */);
```

Webhook registration and lifecycle. No signature verification helper is included.

## types::Batch

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L436)

```text
pub struct Batch {
    pub name: String,
    pub model: Option<String>,
    pub display_name: Option<String>,
    pub state: Option<String>,
    pub priority: Option<String>,
    pub input_config: Option<Value>,
    pub output: Option<Value>,
    pub batch_stats: Option<Value>,
    pub extra: Extra,
}
```

Batch resource returned by update methods. Lifecycle polling returns Operation.

## types::BatchEmbedContentsResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L327)

```text
pub struct BatchEmbedContentsResponse {
    pub embeddings: Vec<Embedding>,
    pub extra: Extra,
}
```

## types::Blob

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L106)

```text
pub struct Blob {
    pub mime_type: String,
    pub data: String,
    pub extra: Extra,
}
```

## types::Candidate

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L261)

```text
pub struct Candidate {
    pub content: Option<Content>,
    pub finish_reason: Option<String>,
    pub index: Option<i64>,
    pub safety_ratings: Vec<Value>,
    pub grounding_metadata: Option<Value>,
    pub citation_metadata: Option<Value>,
    pub extra: Extra,
}
```

## types::Content

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L11)

```text
pub struct Content {
    pub role: Option<String>,
    pub parts: Vec<Part>,
    pub extra: Extra,
}
```

A conversation turn containing text, media, or tool parts.

## types::CountTokensResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L336)

```text
pub struct CountTokensResponse {
    pub total_tokens: i64,
    pub cached_content_token_count: Option<i64>,
    pub extra: Extra,
}
```

## types::EmbedContentRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L297)

```text
pub struct EmbedContentRequest {
    pub content: Content,
    pub task_type: Option<String>,
    pub title: Option<String>,
    pub output_dimensionality: Option<i64>,
    pub embed_content_config: Option<Value>,
    pub extra: Extra,
}
```

## types::EmbedContentResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L320)

```text
pub struct EmbedContentResponse {
    pub embedding: Embedding,
    pub extra: Extra,
}
```

## types::Embedding

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L312)

```text
pub struct Embedding {
    pub values: Vec<f64>,
    pub extra: Extra,
}
```

## types::File

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L377)

```text
pub struct File {
    pub name: String,
    pub display_name: Option<String>,
    pub mime_type: Option<String>,
    pub size_bytes: Option<String>,
    pub uri: Option<String>,
    pub download_uri: Option<String>,
    pub state: Option<String>,
    pub expiration_time: Option<String>,
    pub error: Option<Value>,
    pub extra: Extra,
}
```

## types::FileData

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L115)

```text
pub struct FileData {
    pub mime_type: String,
    pub file_uri: String,
    pub extra: Extra,
}
```

## types::FilesResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L401)

```text
pub struct FilesResponse {
    pub files: Vec<File>,
    pub next_page_token: Option<String>,
    pub extra: Extra,
}
```

## types::FunctionCall

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L123)

```text
pub struct FunctionCall {
    pub id: Option<String>,
    pub name: String,
    pub args: Value,
    pub extra: Extra,
}
```

## types::FunctionResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L134)

```text
pub struct FunctionResponse {
    pub id: Option<String>,
    pub name: String,
    pub response: Value,
    pub extra: Extra,
}
```

## types::GenerateContentRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L189)

```text
pub struct GenerateContentRequest {
    pub contents: Vec<Content>,
    pub tools: Vec<Value>,
    pub tool_config: Option<Value>,
    pub safety_settings: Vec<SafetySetting>,
    pub system_instruction: Option<Content>,
    pub generation_config: Option<GenerationConfig>,
    pub cached_content: Option<String>,
    pub extra: Extra,
}
```

A generateContent request. model belongs in the method argument.

## types::GenerateContentResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L218)

```text
pub struct GenerateContentResponse {
    pub candidates: Vec<Candidate>,
    pub prompt_feedback: Option<Value>,
    pub usage_metadata: Option<UsageMetadata>,
    pub model_version: Option<String>,
    pub response_id: Option<String>,
    pub extra: Extra,
}
```

## types::GenerationConfig

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L146)

```text
pub struct GenerationConfig {Show 14 fields
    pub temperature: Option<f64>,
    pub top_p: Option<f64>,
    pub top_k: Option<i64>,
    pub max_output_tokens: Option<i64>,
    pub candidate_count: Option<i64>,
    pub stop_sequences: Vec<String>,
    pub response_mime_type: Option<String>,
    pub response_schema: Option<Value>,
    pub response_json_schema: Option<Value>,
    pub seed: Option<i64>,
    pub thinking_config: Option<Value>,
    pub response_modalities: Vec<String>,
    pub speech_config: Option<Value>,
    pub extra: Extra,
}
```

Generation parameters; use extra for new or model-specific controls.

## types::Interaction

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L531)

```text
pub struct Interaction {
    pub id: String,
    pub status: Option<String>,
    pub model: Option<String>,
    pub steps: Vec<Value>,
    pub usage: Option<Value>,
    pub extra: Extra,
}
```

## types::InteractionRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L508)

```text
pub struct InteractionRequest {
    pub model: Option<String>,
    pub agent: Option<String>,
    pub input: Value,
    pub system_instruction: Option<String>,
    pub previous_interaction_id: Option<String>,
    pub tools: Vec<Value>,
    pub generation_config: Option<Value>,
    pub background: Option<bool>,
    pub store: Option<bool>,
    pub extra: Extra,
}
```

Interactions use snake_case fields, unlike the older model API.

## types::LiveServerMessage

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L487)

```text
pub struct LiveServerMessage {
    pub setup_complete: Option<Value>,
    pub server_content: Option<Value>,
    pub tool_call: Option<Value>,
    pub tool_call_cancellation: Option<Value>,
    pub go_away: Option<Value>,
    pub session_resumption_update: Option<Value>,
    pub usage_metadata: Option<Value>,
    pub extra: Extra,
}
```

A Gemini Live server event. New event shapes survive in extra.

## types::LiveSetup

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L462)

```text
pub struct LiveSetup {
    pub model: String,
    pub generation_config: Option<GenerationConfig>,
    pub system_instruction: Option<Content>,
    pub tools: Vec<Value>,
    pub realtime_input_config: Option<Value>,
    pub session_resumption: Option<Value>,
    pub context_window_compression: Option<Value>,
    pub input_audio_transcription: Option<Value>,
    pub output_audio_transcription: Option<Value>,
    pub extra: Extra,
}
```

Initial Gemini Live session configuration. Send through Client::live_connect.

## types::Model

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L346)

```text
pub struct Model {
    pub name: String,
    pub display_name: Option<String>,
    pub description: Option<String>,
    pub version: Option<String>,
    pub input_token_limit: Option<i64>,
    pub output_token_limit: Option<i64>,
    pub supported_generation_methods: Vec<String>,
    pub extra: Extra,
}
```

## types::ModelsResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L366)

```text
pub struct ModelsResponse {
    pub models: Vec<Model>,
    pub next_page_token: Option<String>,
    pub extra: Extra,
}
```

## types::Operation

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L419)

```text
pub struct Operation {
    pub name: String,
    pub done: bool,
    pub metadata: Option<Value>,
    pub response: Option<Value>,
    pub error: Option<Value>,
    pub extra: Extra,
}
```

Long-running operation. Poll its name until done is true.

## types::Part

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L43)

```text
pub struct Part {
    pub text: Option<String>,
    pub inline_data: Option<Blob>,
    pub file_data: Option<FileData>,
    pub function_call: Option<FunctionCall>,
    pub function_response: Option<FunctionResponse>,
    pub thought: Option<bool>,
    pub thought_signature: Option<String>,
    pub extra: Extra,
}
```

One content part. The API generally expects one payload field per part.

## types::SafetySetting

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L179)

```text
pub struct SafetySetting {
    pub category: String,
    pub threshold: String,
    pub extra: Extra,
}
```

## types::UploadFileResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L411)

```text
pub struct UploadFileResponse {
    pub file: File,
    pub extra: Extra,
}
```

## types::UsageMetadata

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L280)

```text
pub struct UsageMetadata {
    pub prompt_token_count: Option<i64>,
    pub candidates_token_count: Option<i64>,
    pub total_token_count: Option<i64>,
    pub cached_content_token_count: Option<i64>,
    pub thoughts_token_count: Option<i64>,
    pub extra: Extra,
}
```

## types::EmbedContentBatch

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L457)

```text
pub type EmbedContentBatch = Batch;
```

## types::Extra

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L6)

```text
pub type Extra = Map<String, Value>;
```

Additional request or response fields supported by the provider.

## types::GenerateContentBatch

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/src/types.rs#L456)

```text
pub type GenerateContentBatch = Batch;
```

