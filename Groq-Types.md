# Groq types and fields

[Home](Home) · [Groq methods](Groq-API)

Generated from Prism `3d09840`. Public fields, aliases, enum variants, and function declarations follow. Flattened `extra` maps retain provider fields beyond the typed schema. Types from reexported dependencies are documented by those dependencies.

## BASE_URL

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L26)

```text
pub const BASE_URL: &str = "https://api.groq.com/";
```

Origin used by the public Groq API.

## AudioSource

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L663)

```text
pub enum AudioSource {
    File {
        filename: String,
        bytes: Vec<u8>,
        mime_type: Option<String>,
    },
    Url(String),
}
```

Uploaded audio bytes or a URL passed to Groq.

## Content

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L13)

```text
pub enum Content {
    Text(String),
    Parts(Vec<ContentPart>),
}
```

A chat message’s text or multimodal content.

## Audio

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L261)

```text
pub struct Audio<'a>(/* private fields */);
```

Audio endpoint collection.

## AudioRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L674)

```text
pub struct AudioRequest {
    pub model: String,
    pub source: AudioSource,
    pub language: Option<String>,
    pub prompt: Option<String>,
    pub response_format: Option<String>,
    pub temperature: Option<f64>,
    pub timestamp_granularities: Vec<String>,
    pub extra: Vec<(String, String)>,
}
```

Multipart speech recognition parameters. This consumes its bytes on send.

## Batch

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L597)

```text
pub struct Batch {Show 21 fields
    pub id: String,
    pub object: String,
    pub endpoint: String,
    pub input_file_id: String,
    pub completion_window: String,
    pub status: String,
    pub created_at: u64,
    pub output_file_id: Option<String>,
    pub error_file_id: Option<String>,
    pub errors: Option<Value>,
    pub request_counts: Option<RequestCounts>,
    pub metadata: Option<Value>,
    pub cancelled_at: Option<u64>,
    pub cancelling_at: Option<u64>,
    pub completed_at: Option<u64>,
    pub expires_at: Option<u64>,
    pub expired_at: Option<u64>,
    pub failed_at: Option<u64>,
    pub finalizing_at: Option<u64>,
    pub in_progress_at: Option<u64>,
    pub extra: Extra,
}
```

## BatchItem

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L646)

```text
pub struct BatchItem<T = Value> {
    pub custom_id: String,
    pub method: String,
    pub url: String,
    pub body: T,
    pub extra: Extra,
}
```

One JSONL input record for the batch endpoint.

## BatchRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L576)

```text
pub struct BatchRequest {
    pub input_file_id: String,
    pub endpoint: String,
    pub completion_window: String,
    pub metadata: Option<Value>,
    pub extra: Extra,
}
```

## Batches

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L214)

```text
pub struct Batches<'a>(/* private fields */);
```

Batch job resource.

## Chat

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L94)

```text
pub struct Chat<'a>(/* private fields */);
```

Chat completions resource.

## ChatChunk

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L363)

```text
pub struct ChatChunk {
    pub id: String,
    pub object: String,
    pub created: u64,
    pub model: String,
    pub choices: Vec<ChunkChoice>,
    pub usage: Option<Usage>,
    pub x_groq: Option<Value>,
    pub system_fingerprint: Option<String>,
    pub service_tier: Option<String>,
    pub extra: Extra,
}
```

A streamed chat event. Usage-only chunks may have an empty choices array.

## ChatCompletion

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L327)

```text
pub struct ChatCompletion {
    pub id: String,
    pub object: String,
    pub created: u64,
    pub model: String,
    pub choices: Vec<Choice>,
    pub usage: Option<Usage>,
    pub system_fingerprint: Option<String>,
    pub service_tier: Option<String>,
    pub x_groq: Option<Value>,
    pub usage_breakdown: Option<Value>,
    pub mcp_list_tools: Option<Vec<Value>>,
    pub extra: Extra,
}
```

## ChatRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L242)

```text
pub struct ChatRequest {Show 37 fields
    pub model: String,
    pub messages: Vec<Message>,
    pub citation_options: Option<String>,
    pub compound_custom: Option<Value>,
    pub disable_tool_validation: Option<bool>,
    pub documents: Option<Vec<Value>>,
    pub exclude_domains: Option<Vec<String>>,
    pub frequency_penalty: Option<f64>,
    pub function_call: Option<Value>,
    pub functions: Option<Vec<Function>>,
    pub include_domains: Option<Vec<String>>,
    pub include_reasoning: Option<bool>,
    pub logit_bias: Option<BTreeMap<String, f64>>,
    pub logprobs: Option<bool>,
    pub max_completion_tokens: Option<u64>,
    pub max_tokens: Option<u64>,
    pub metadata: Option<Value>,
    pub n: Option<u32>,
    pub parallel_tool_calls: Option<bool>,
    pub presence_penalty: Option<f64>,
    pub reasoning_effort: Option<String>,
    pub reasoning_format: Option<String>,
    pub response_format: Option<ResponseFormat>,
    pub search_settings: Option<Value>,
    pub seed: Option<i64>,
    pub service_tier: Option<String>,
    pub stop: Option<Value>,
    pub store: Option<bool>,
    pub stream: Option<bool>,
    pub stream_options: Option<Value>,
    pub temperature: Option<f64>,
    pub tool_choice: Option<Value>,
    pub tools: Option<Vec<Tool>>,
    pub top_logprobs: Option<u32>,
    pub top_p: Option<f64>,
    pub user: Option<String>,
    pub extra: Extra,
}
```

Typed chat request covering every top-level field in Groq’s API reference. Groq itself validates model-specific parameter support.

## Choice

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L350)

```text
pub struct Choice {
    pub index: u32,
    pub message: Message,
    pub finish_reason: Option<String>,
    pub logprobs: Option<Value>,
    pub extra: Extra,
}
```

## ChunkChoice

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L382)

```text
pub struct ChunkChoice {
    pub index: u32,
    pub delta: Message,
    pub finish_reason: Option<String>,
    pub logprobs: Option<Value>,
    pub extra: Extra,
}
```

## Client

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L30)

```text
pub struct Client { /* private fields */ }
```

Cloneable async Groq client backed by a shared HTTP connection pool.

## ContentPart

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L37)

```text
pub struct ContentPart {
    pub kind: String,
    pub text: Option<String>,
    pub image_url: Option<ImageUrl>,
    pub input_audio: Option<InputAudio>,
    pub extra: Extra,
}
```

Extensible multimodal chat content part.

## Deletion

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L567)

```text
pub struct Deletion {
    pub id: String,
    pub object: String,
    pub deleted: bool,
    pub extra: Extra,
}
```

## File

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L555)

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

## Files

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L161)

```text
pub struct Files<'a>(/* private fields */);
```

Multipart file uploads and binary downloads.

## FineTuning

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L812)

```text
pub struct FineTuning {
    pub id: String,
    pub name: String,
    pub base_model: String,
    pub kind: String,
    pub input_file_id: String,
    pub created_at: u64,
    pub fine_tuned_model: String,
    pub extra: Extra,
}
```

## FineTuningRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L799)

```text
pub struct FineTuningRequest {
    pub base_model: Option<String>,
    pub input_file_id: Option<String>,
    pub name: Option<String>,
    pub kind: Option<String>,
    pub extra: Extra,
}
```

## FineTuningResponse

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L825)

```text
pub struct FineTuningResponse {
    pub id: String,
    pub object: String,
    pub data: FineTuning,
    pub extra: Extra,
}
```

## FineTunings

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L240)

```text
pub struct FineTunings<'a>(/* private fields */);
```

Closed-beta fine tuning metadata resource.

## Function

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L162)

```text
pub struct Function {
    pub name: String,
    pub description: Option<String>,
    pub parameters: Option<Value>,
    pub strict: Option<bool>,
    pub extra: Extra,
}
```

Function tool declaration with an arbitrary JSON Schema.

## FunctionCall

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L136)

```text
pub struct FunctionCall {
    pub name: Option<String>,
    pub arguments: String,
    pub extra: Extra,
}
```

Function invocation. Streaming chunks can omit the name and contain partial arguments.

## ImageUrl

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L72)

```text
pub struct ImageUrl {
    pub url: String,
    pub detail: Option<String>,
    pub extra: Extra,
}
```

## InputAudio

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L81)

```text
pub struct InputAudio {
    pub data: String,
    pub format: String,
    pub extra: Extra,
}
```

## JsonSchema

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L228)

```text
pub struct JsonSchema {
    pub name: String,
    pub schema: Value,
    pub description: Option<String>,
    pub strict: Option<bool>,
    pub extra: Extra,
}
```

## List

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L515)

```text
pub struct List<T> {
    pub object: String,
    pub data: Vec<T>,
    pub first_id: Option<String>,
    pub last_id: Option<String>,
    pub has_more: Option<bool>,
    pub extra: Extra,
}
```

A provider list page; pagination metadata is retained.

## ListOptions

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L529)

```text
pub struct ListOptions {
    pub after: Option<String>,
    pub limit: Option<u32>,
    pub extra: BTreeMap<String, String>,
}
```

## Message

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L91)

```text
pub struct Message {
    pub role: String,
    pub content: Option<Content>,
    pub name: Option<String>,
    pub tool_call_id: Option<String>,
    pub tool_calls: Option<Vec<ToolCall>>,
    pub function_call: Option<FunctionCall>,
    pub reasoning: Option<String>,
    pub extra: Extra,
}
```

Conversation message. String roles also permit future provider additions.

## Model

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L496)

```text
pub struct Model {
    pub id: String,
    pub object: String,
    pub created: u64,
    pub owned_by: String,
    pub active: Option<bool>,
    pub context_window: Option<u64>,
    pub max_completion_tokens: Option<u64>,
    pub public_apps: Option<Value>,
    pub extra: Extra,
}
```

Model information; no model-name enum restricts new releases.

## Models

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L148)

```text
pub struct Models<'a>(/* private fields */);
```

Model discovery resource.

## RequestCounts

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L636)

```text
pub struct RequestCounts {
    pub total: u64,
    pub completed: u64,
    pub failed: u64,
    pub extra: Extra,
}
```

## Response

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L465)

```text
pub struct Response {
    pub id: String,
    pub object: String,
    pub model: String,
    pub status: String,
    pub created_at: u64,
    pub output: Vec<Value>,
    pub usage: Option<Value>,
    pub error: Option<Value>,
    pub incomplete_details: Option<Value>,
    pub extra: Extra,
}
```

## ResponseFormat

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L199)

```text
pub struct ResponseFormat {
    pub kind: String,
    pub json_schema: Option<JsonSchema>,
    pub extra: Extra,
}
```

Structured output configuration, supporting text, JSON mode, and JSON Schema.

## ResponseRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L418)

```text
pub struct ResponseRequest {Show 18 fields
    pub model: String,
    pub input: Value,
    pub instructions: Option<String>,
    pub max_output_tokens: Option<u64>,
    pub metadata: Option<Value>,
    pub parallel_tool_calls: Option<bool>,
    pub reasoning: Option<Value>,
    pub service_tier: Option<String>,
    pub store: Option<bool>,
    pub stream: Option<bool>,
    pub temperature: Option<f64>,
    pub text: Option<Value>,
    pub tool_choice: Option<Value>,
    pub tools: Option<Vec<Value>>,
    pub top_p: Option<f64>,
    pub truncation: Option<String>,
    pub user: Option<String>,
    pub extra: Extra,
}
```

Responses beta request. Polymorphic inputs use JSON to retain every wire form.

## Responses

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/lib.rs#L122)

```text
pub struct Responses<'a>(/* private fields */);
```

Responses beta resource. Only create is documented by Groq.

## SpeechRequest

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L770)

```text
pub struct SpeechRequest {
    pub model: String,
    pub input: String,
    pub voice: String,
    pub response_format: Option<String>,
    pub sample_rate: Option<u32>,
    pub speed: Option<f64>,
    pub extra: Extra,
}
```

## Tool

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L175)

```text
pub struct Tool {
    pub kind: String,
    pub function: Option<Function>,
    pub extra: Extra,
}
```

## ToolCall

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L147)

```text
pub struct ToolCall {
    pub index: Option<u32>,
    pub id: Option<String>,
    pub kind: Option<String>,
    pub function: Option<FunctionCall>,
    pub extra: Extra,
}
```

Returned tool call or streaming tool-call delta. Calls are never executed by this SDK.

## Transcription

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L751)

```text
pub struct Transcription {
    pub text: String,
    pub task: Option<String>,
    pub language: Option<String>,
    pub duration: Option<f64>,
    pub words: Option<Vec<Value>>,
    pub segments: Option<Vec<Value>>,
    pub x_groq: Option<Value>,
    pub extra: Extra,
}
```

Recognition response, including optional verbose segment and word timings.

## Usage

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L393)

```text
pub struct Usage {
    pub prompt_tokens: Option<u64>,
    pub completion_tokens: Option<u64>,
    pub total_tokens: Option<u64>,
    pub queue_time: Option<f64>,
    pub prompt_time: Option<f64>,
    pub completion_time: Option<f64>,
    pub total_time: Option<f64>,
    pub prompt_tokens_details: Option<Value>,
    pub completion_tokens_details: Option<Value>,
    pub extra: Extra,
}
```

## Extra

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/src/types.rs#L8)

```text
pub type Extra = BTreeMap<String, Value>;
```

Unknown JSON properties, kept for forwards compatibility.

