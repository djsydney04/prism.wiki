# OpenAI types and fields

[Home](Home) · [OpenAI methods](OpenAI-API)

Generated from Prism `3d09840`. Public fields, aliases, enum variants, and function declarations follow. Flattened `extra` maps retain provider fields beyond the typed schema. Types from reexported dependencies are documented by those dependencies.

## BASE_URL

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/lib.rs#L33)

```text
pub const BASE_URL: &str = "https://api.openai.com/v1/";
```

Default OpenAI REST root. Custom roots support gateways and local mock tests.

## Audio

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L41)

```text
pub struct Audio<'a> { /* private fields */ }
```

## Chat

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L39)

```text
pub struct Chat<'a> { /* private fields */ }
```

## Client

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/lib.rs#L37)

```text
pub struct Client { /* private fields */ }
```

Authenticated OpenAI REST client backed by the shared secure HTTP transport.

## Embeddings

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L40)

```text
pub struct Embeddings<'a> { /* private fields */ }
```

## Files

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L43)

```text
pub struct Files<'a> { /* private fields */ }
```

## Images

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L42)

```text
pub struct Images<'a> { /* private fields */ }
```

## Moderations

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L44)

```text
pub struct Moderations<'a> { /* private fields */ }
```

## Responses

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/resources.rs#L38)

```text
pub struct Responses<'a> { /* private fields */ }
```

## types::EmbeddingVector

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L282)

```text
pub enum EmbeddingVector {
    Float(Vec<f64>),
    Base64(String),
}
```

## types::BatchRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L422)

```text
pub struct BatchRequest {
    pub input_file_id: String,
    pub endpoint: String,
    pub completion_window: String,
    pub extra: Extra,
}
```

Input to POST /batches.

## types::ChatChoice

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L202)

```text
pub struct ChatChoice {
    pub index: u64,
    pub message: ChatMessage,
    pub finish_reason: Option<String>,
    pub extra: Extra,
}
```

## types::ChatChunkChoice

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L227)

```text
pub struct ChatChunkChoice {
    pub index: u64,
    pub delta: Value,
    pub finish_reason: Option<String>,
    pub extra: Extra,
}
```

## types::ChatCompletion

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L189)

```text
pub struct ChatCompletion {
    pub id: String,
    pub object: String,
    pub created: u64,
    pub model: String,
    pub choices: Vec<ChatChoice>,
    pub usage: Option<Value>,
    pub extra: Extra,
}
```

A non-streaming chat completion.

## types::ChatCompletionChunk

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L213)

```text
pub struct ChatCompletionChunk {
    pub id: String,
    pub object: String,
    pub created: u64,
    pub model: String,
    pub choices: Vec<ChatChunkChoice>,
    pub usage: Option<Value>,
    pub extra: Extra,
}
```

A streaming chat completion chunk. delta retains new tool and audio data.

## types::ChatCompletionRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L155)

```text
pub struct ChatCompletionRequest {
    pub model: String,
    pub messages: Vec<ChatMessage>,
    pub temperature: Option<f64>,
    pub max_completion_tokens: Option<u64>,
    pub tools: Option<Vec<Value>>,
    pub tool_choice: Option<Value>,
    pub response_format: Option<Value>,
    pub extra: Extra,
}
```

Input to POST /chat/completions. Streaming is chosen by the method.

## types::ChatMessage

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L108)

```text
pub struct ChatMessage {
    pub role: String,
    pub content: Option<Value>,
    pub name: Option<String>,
    pub tool_call_id: Option<String>,
    pub tool_calls: Option<Vec<Value>>,
    pub extra: Extra,
}
```

A chat message with support for text, multimodal input, and tool calls.

## types::Embedding

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L272)

```text
pub struct Embedding {
    pub object: String,
    pub index: u64,
    pub embedding: EmbeddingVector,
    pub extra: Extra,
}
```

## types::EmbeddingRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L238)

```text
pub struct EmbeddingRequest {
    pub model: String,
    pub input: Value,
    pub encoding_format: Option<String>,
    pub dimensions: Option<u64>,
    pub extra: Extra,
}
```

Input to embeddings. input may be strings or token arrays.

## types::EmbeddingResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L262)

```text
pub struct EmbeddingResponse {
    pub object: String,
    pub model: String,
    pub data: Vec<Embedding>,
    pub usage: Value,
    pub extra: Extra,
}
```

## types::File

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L377)

```text
pub struct File {
    pub id: String,
    pub object: String,
    pub bytes: u64,
    pub created_at: u64,
    pub filename: String,
    pub purpose: String,
    pub extra: Extra,
}
```

## types::FineTuningRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L443)

```text
pub struct FineTuningRequest {
    pub model: String,
    pub training_file: String,
    pub validation_file: Option<String>,
    pub suffix: Option<String>,
    pub extra: Extra,
}
```

Input to fine-tuning jobs; methods and hyperparameters use extra.

## types::ImageData

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L365)

```text
pub struct ImageData {
    pub b64_json: Option<String>,
    pub url: Option<String>,
    pub revised_prompt: Option<String>,
    pub extra: Extra,
}
```

## types::ImageRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L329)

```text
pub struct ImageRequest {
    pub model: String,
    pub prompt: String,
    pub n: Option<u64>,
    pub size: Option<String>,
    pub quality: Option<String>,
    pub extra: Extra,
}
```

## types::ImageResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L356)

```text
pub struct ImageResponse {
    pub created: u64,
    pub data: Vec<ImageData>,
    pub extra: Extra,
}
```

## types::List

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L390)

```text
pub struct List<T> {
    pub data: Vec<T>,
    pub object: Option<String>,
    pub has_more: Option<bool>,
    pub first_id: Option<String>,
    pub last_id: Option<String>,
    pub extra: Extra,
}
```

Cursor pages retain extra pagination fields and unknown item properties.

## types::ModerationRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L467)

```text
pub struct ModerationRequest {
    pub input: Value,
    pub model: Option<String>,
    pub extra: Extra,
}
```

## types::ModerationResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L486)

```text
pub struct ModerationResponse {
    pub id: String,
    pub model: String,
    pub results: Vec<ModerationResult>,
    pub extra: Extra,
}
```

## types::ModerationResult

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L495)

```text
pub struct ModerationResult {
    pub flagged: bool,
    pub categories: BTreeMap<String, bool>,
    pub category_scores: BTreeMap<String, f64>,
    pub extra: Extra,
}
```

## types::Response

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L68)

```text
pub struct Response {
    pub id: String,
    pub object: String,
    pub model: String,
    pub status: Option<String>,
    pub output: Vec<Value>,
    pub usage: Option<Value>,
    pub error: Option<Value>,
    pub extra: Extra,
}
```

Responses API result. Output items retain all tool and modality variants.

## types::ResponseRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L30)

```text
pub struct ResponseRequest {
    pub model: String,
    pub input: Value,
    pub instructions: Option<String>,
    pub max_output_tokens: Option<u64>,
    pub previous_response_id: Option<String>,
    pub tools: Option<Vec<Value>>,
    pub tool_choice: Option<Value>,
    pub store: Option<bool>,
    pub extra: Extra,
}
```

Input to POST /responses.

## types::SpeechRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L289)

```text
pub struct SpeechRequest {
    pub model: String,
    pub input: String,
    pub voice: Value,
    pub response_format: Option<String>,
    pub instructions: Option<String>,
    pub speed: Option<f64>,
    pub extra: Extra,
}
```

Text-to-speech input. Voice and format names are deliberately open strings.

## types::Transcription

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L322)

```text
pub struct Transcription {
    pub text: String,
    pub extra: Extra,
}
```

## types::Extra

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/types.rs#L12)

```text
pub type Extra = BTreeMap<String, Value>;
```

Additional provider-defined request or response properties.

## webhooks::WebhookError

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/webhooks.rs#L42)

```text
#[non_exhaustive]pub enum WebhookError {
    InvalidSecret,
    MissingHeader(&'static str),
    InvalidHeader(&'static str),
    InvalidTimestamp,
    TimestampTooOld,
    TimestampInFuture,
    InvalidSignature,
    ClockBeforeUnixEpoch,
    Json(Error),
}
```

Rejected signature, timestamp, configuration, header, or verified JSON. Errors never include the signing secret or supplied signature.

## webhooks::VerifiedWebhook

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/webhooks.rs#L125)

```text
pub struct VerifiedWebhook<'a> { /* private fields */ }
```

A verified raw webhook body and authenticated delivery metadata. This value can only be constructed by successful verification.

## webhooks::WebhookHeaders

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/webhooks.rs#L82)

```text
pub struct WebhookHeaders<'a> {
    pub id: &'a str,
    pub timestamp: &'a str,
    pub signature: &'a str,
}
```

Required request header values. Preserve them exactly as received.

## webhooks::WebhookVerifier

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/webhooks.rs#L158)

```text
pub struct WebhookVerifier { /* private fields */ }
```

Reusable verifier for one endpoint signing secret. Cloning preserves its configuration; Debug redacts the cryptographic key state.

## webhooks::WebhookResult

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/src/webhooks.rs#L36)

```text
pub type WebhookResult<T> = Result<T, WebhookError>;
```

Result for local webhook verification, independent of HTTP client errors.

