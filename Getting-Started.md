# Getting started

[Home](Home) · [Examples](Examples) · [Troubleshooting](Troubleshooting)

Prism provides independent, unofficial async Rust SDKs. Install only the provider crates you need. Rust 1.88 or later and a Tokio runtime are required. Clients are cheap to clone and share their connection pool. Rustls supplies TLS; system OpenSSL is unnecessary.

## 1. Create a project

```sh
cargo new prism-demo
cd prism-demo
```

Add the required dependencies to `Cargo.toml`:

```toml
[dependencies]
prism-openai = "0.2.2"
prism-gemini = "0.2.2"
prism-groq = "0.2.2"
tokio = { version = "1", features = ["macros", "rt-multi-thread", "time"] }
futures-util = "0.3"
```

The examples use each provider's reexported `serde_json`; a direct dependency is optional. Add `prism-ai-core = "0.2.2"` when using its transport or pagination types directly. If a version is not yet published, use a local `path` dependency to the matching `crates/` directory in a Prism checkout.

## 2. Configure credentials and models

| Provider | Credential variable | Model variable used in examples | Default REST base |
| --- | --- | --- | --- |
| OpenAI | `OPENAI_API_KEY` | `OPENAI_MODEL` | `https://api.openai.com/v1/` |
| Gemini | `GEMINI_API_KEY` | `GEMINI_MODEL` | `https://generativelanguage.googleapis.com` |
| Groq | `GROQ_API_KEY` | `GROQ_MODEL` | `https://api.groq.com/` |

Set credentials in your shell or deployment's secret configuration. For example, replace the placeholder before running:

```sh
export OPENAI_API_KEY='YOUR_API_KEY'
export OPENAI_MODEL='YOUR_AVAILABLE_MODEL_ID'
```

Set the corresponding Gemini or Groq variables when using those providers. Prism does not load `.env` files. Model variables are conventions used by examples; the library accepts the model string supplied in each request. Keep credentials out of committed source. Choose models enabled for the requested operation in your account.

## 3. Make your first request

Paste one of the following programs into `src/main.rs`, then run `cargo run`.

### OpenAI Responses

```rust
use prism_openai::{Client, ResponseRequest};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = Client::from_env()?;
    let response = client.responses().create(&ResponseRequest::new(
        std::env::var("OPENAI_MODEL")?, "Explain Rust ownership in one sentence.",
    )).await?;
    println!("{}", response.output_text());
    Ok(())
}
```

### Gemini content generation

```rust
use prism_gemini::{Client, GenerateContentRequest};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = Client::from_env()?;
    let response = client.models().generate_content(
        &std::env::var("GEMINI_MODEL")?,
        &GenerateContentRequest::text("Explain Rust ownership in one sentence."),
    ).await?;
    println!("{}", response.text());
    Ok(())
}
```

### Groq chat

```rust
use prism_groq::{ChatRequest, Client, Message};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = Client::from_env()?;
    let response = client.chat().create(&ChatRequest::new(
        std::env::var("GROQ_MODEL")?,
        vec![Message::user("Explain Rust ownership in one sentence.")],
    )).await?;
    for choice in response.choices {
        println!("{:?}", choice.message.content);
    }
    Ok(())
}
```

## Request flow

```mermaid
flowchart LR
    App[Your Tokio application] --> OpenAI[prism-openai]
    App --> Gemini[prism-gemini]
    App --> Groq[prism-groq]
    OpenAI --> Core[prism-ai-core]
    Gemini --> Core
    Groq --> Core
    Core --> HTTP[REST and multipart]
    Core --> SSE[SSE streams]
    Core --> WS[WebSocket sessions]
```

Provider crates add request types and routing. The shared core handles connections, authentication, bounds, errors, and transport protocols. See [Core transport examples](Core-Transport) for direct use.

## 4. Find the operation you need

| Goal | Read next |
| --- | --- |
| Consume tokens as they arrive | [Streaming and WebSockets](Streaming-and-WebSockets) |
| Call functions or request JSON | [Tools and structured output](Tools-and-Structured-Output) |
| Upload documents, transcribe audio, or create a batch | [Files, media, and batches](Files-Media-and-Batches) |
| Use a less common API or a new parameter | [Advanced resources](Advanced-Resources) |
| Change timeouts, endpoints, or headers | [Configuration](Configuration) |
| Find every method signature or public field | [OpenAI API](OpenAI-API), [Gemini API](Gemini-API), [Groq API](Groq-API), [Core API](Core-API) |

These programs make real provider requests and may incur usage charges. The examples are compiled offline; provider access and model-specific schema acceptance require your own integration testing.
