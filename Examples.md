# Runnable examples

[Home](Home) · [Getting started](Getting-Started)

Run these from a checkout of [Prism](https://github.com/djsydney04/prism). Set the matching provider key first. These programs contact real provider APIs. Set model environment variables to IDs available to your account. Source is embedded below so every example can also be copied into a project.

## openai: advanced

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/examples/advanced.rs)

```sh
cargo run -p prism-openai --example advanced
```

```rust
use prism_openai::{
    serde_json::{json, Value},
    BatchRequest, Client, List,
};

#[tokio::main]
async fn main() -> prism_openai::Result<()> {
    let client = Client::from_env()?;
    // This read-only example lists models without creating a billable generation.
    let models: List<Value> = client.models().list(&[]).await?;
    println!("{} available models", models.data.len());

    // Build advanced operations as data; nothing is submitted until explicitly awaited.
    let _batch = BatchRequest::new("file_example", "/v1/responses");
    let _vector_search = client.vector_stores().child("vs_example").action("search");
    let _query = json!({"query":"Rust borrowing"});
    Ok(())
}
```

## openai: responses

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/examples/responses.rs)

```sh
cargo run -p prism-openai --example responses
```

```rust
use prism_openai::{Client, ResponseRequest};

#[tokio::main]
async fn main() -> prism_openai::Result<()> {
    let client = Client::from_env()?;
    let model = std::env::var("OPENAI_MODEL")
        .expect("set OPENAI_MODEL to a model available to your account");
    let response = client
        .responses()
        .create(&ResponseRequest::new(model, "Say hello in one sentence."))
        .await?;
    println!("{}", response.output_text());
    Ok(())
}
```

## openai: stream

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/examples/stream.rs)

```sh
cargo run -p prism-openai --example stream
```

```rust
use futures_util::StreamExt;
use prism_openai::{serde_json::Value, Client, ResponseRequest};

#[tokio::main]
async fn main() -> prism_openai::Result<()> {
    let client = Client::from_env()?;
    let model = std::env::var("OPENAI_MODEL")
        .expect("set OPENAI_MODEL to a model available to your account");
    let mut events = client
        .responses()
        .stream(&ResponseRequest::new(model, "Explain borrowing briefly."))
        .await?;
    while let Some(event) = events.next().await {
        let body: Value = event?.json()?;
        if body["type"] == "response.output_text.delta" {
            if let Some(delta) = body["delta"].as_str() {
                print!("{delta}");
            }
        }
    }
    println!();
    Ok(())
}
```

## openai: websocket

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/openai/examples/websocket.rs)

```sh
cargo run -p prism-openai --example websocket
```

```rust
use prism_openai::{
    serde_json::{json, Value},
    Client,
};

#[tokio::main]
async fn main() -> prism_openai::Result<()> {
    let client = Client::from_env()?;
    let model = std::env::var("OPENAI_MODEL")
        .expect("set OPENAI_MODEL to a model available to your account");
    let mut session = client.responses().connect().await?;
    session
        .send_json(&json!({
            "type":"response.create", "model":model, "input":"Explain ownership in one sentence."
        }))
        .await?;
    let mut completed = false;
    while let Some(event) = session.recv_json::<Value>().await? {
        match event["type"].as_str() {
            Some("response.output_text.delta") => {
                if let Some(delta) = event["delta"].as_str() {
                    print!("{delta}");
                }
            }
            Some("response.completed") => {
                println!();
                completed = true;
                break;
            }
            Some("error" | "response.failed" | "response.incomplete") => {
                return Err(prism_openai::Error::Protocol(
                    "response did not complete successfully".into(),
                ));
            }
            _ => {}
        }
    }
    session.close().await?;
    if !completed {
        return Err(prism_openai::Error::Protocol(
            "connection closed before the response completed".into(),
        ));
    }
    Ok(())
}
```

## gemini: generate

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/examples/generate.rs)

```sh
cargo run -p prism-gemini --example generate
```

```rust
use prism_gemini::{Client, GenerateContentRequest};

#[tokio::main]
async fn main() -> prism_gemini::Result<()> {
    let client = Client::from_env()?;
    let model = std::env::var("GEMINI_MODEL").unwrap_or_else(|_| "gemini-flash-latest".into());
    let response = client
        .models()
        .generate_content(
            &model,
            &GenerateContentRequest::text("Explain Rust ownership in one paragraph."),
        )
        .await?;
    println!("{}", response.text());
    Ok(())
}
```

## gemini: live

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/examples/live.rs)

```sh
cargo run -p prism-gemini --example live
```

```rust
use prism_gemini::{json, Client, LiveServerMessage};

#[tokio::main]
async fn main() -> prism_gemini::Result<()> {
    let client = Client::from_env()?;
    let model = std::env::var("GEMINI_LIVE_MODEL").unwrap_or_else(|_| "gemini-3.8-live".into());
    let mut session = client
        .live_connect(&json!({
            "model": format!("models/{model}"),
            "generationConfig": {"responseModalities": ["AUDIO"]},
            "outputAudioTranscription": {}
        }))
        .await?;
    while let Some(event) = session.recv_json::<LiveServerMessage>().await? {
        if event.setup_complete.is_some() {
            break;
        }
    }
    session
        .send_json(&json!({"clientContent": {
            "turns": [{"role":"user","parts":[{"text":"Say hello."}]}],
            "turnComplete": true
        }}))
        .await?;
    while let Some(event) = session.recv_json::<LiveServerMessage>().await? {
        if let Some(content) = event.server_content {
            if let Some(text) = content["outputTranscription"]["text"].as_str() {
                print!("{text}");
            }
            if content["turnComplete"] == true {
                break;
            }
        }
    }
    println!();
    session.close().await?;
    Ok(())
}
```

## gemini: stream

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/gemini/examples/stream.rs)

```sh
cargo run -p prism-gemini --example stream
```

```rust
use futures_util::StreamExt;
use prism_gemini::{Client, GenerateContentRequest, GenerateContentResponse};

#[tokio::main]
async fn main() -> prism_gemini::Result<()> {
    let client = Client::from_env()?;
    let model = std::env::var("GEMINI_MODEL").unwrap_or_else(|_| "gemini-flash-latest".into());
    let mut stream = client
        .models()
        .stream_generate_content(
            &model,
            &GenerateContentRequest::text("Tell a short story about a crab."),
        )
        .await?;
    while let Some(event) = stream.next().await {
        let chunk: GenerateContentResponse = event?.json()?;
        print!("{}", chunk.text());
    }
    println!();
    Ok(())
}
```

## groq: chat

[Source](https://github.com/djsydney04/prism/blob/3d0984033d6377487109b97b2bb4fff6f3fe785d/crates/groq/examples/chat.rs)

```sh
cargo run -p prism-groq --example chat
```

```rust
use prism_groq::{ChatRequest, Client, Message};

#[tokio::main]
async fn main() -> prism_groq::Result<()> {
    let client = Client::from_env()?;
    let model = std::env::var("GROQ_MODEL").unwrap_or_else(|_| "llama-3.3-70b-versatile".into());
    let request = ChatRequest::new(
        model,
        vec![Message::user("Explain Rust ownership in one sentence.")],
    );
    let result = client.chat().create(&request).await?;
    for choice in result.choices {
        println!("{:?}", choice.message.content);
    }
    Ok(())
}
```

