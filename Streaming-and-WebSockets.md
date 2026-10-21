# Streaming and WebSockets

[Home](Home) · [Examples](Examples) · [Configuration](Configuration)

## SSE: read envelopes, then provider data

`EventStream` yields `Result<SseEvent>`. Envelopes preserve `data`, event name, ID, and retry metadata. `event.json::<T>()` decodes JSON. The transport handles SSE framing and `[DONE]`; application code handles provider error events, completion states, tool fragments, and partial output. Transport errors can occur while opening a stream or later as stream items.

### OpenAI Responses text deltas

```rust
use futures_util::StreamExt;
use prism_openai::{Client, ResponseRequest, Value};

async fn stream_text(client: &Client, model: &str) -> prism_openai::Result<()> {
    let mut stream = client.responses().stream(&ResponseRequest::new(model, "Tell a story.")).await?;
    let mut completed = false;
    while let Some(event) = stream.next().await {
        let event = event?;
        let data: Value = event.json()?;
        match data["type"].as_str().or(event.event.as_deref()) {
            Some("response.output_text.delta") => {
                if let Some(text) = data["delta"].as_str() { print!("{text}"); }
            }
            Some("response.completed") => { completed = true; break; }
            Some("error" | "response.failed" | "response.incomplete") => {
                return Err(prism_openai::Error::Protocol("generation did not complete".into()));
            }
            _ => {}
        }
    }
    if !completed {
        return Err(prism_openai::Error::Protocol("stream ended before completion".into()));
    }
    Ok(())
}
```

### Gemini generated content

```rust
use futures_util::StreamExt;
use prism_gemini::{Client, GenerateContentRequest, GenerateContentResponse};

async fn stream_text(client: &Client, model: &str) -> prism_gemini::Result<()> {
    let mut stream = client.models().stream_generate_content(
        model, &GenerateContentRequest::text("Tell a story."),
    ).await?;
    while let Some(event) = stream.next().await {
        let chunk: GenerateContentResponse = event?.json()?;
        print!("{}", chunk.text());
    }
    Ok(())
}
```

### Groq chat deltas

```rust
use futures_util::StreamExt;
use prism_groq::{ChatChunk, ChatRequest, Client, Content, Message};

async fn stream_text(client: &Client, model: &str) -> prism_groq::Result<()> {
    let mut stream = client.chat().stream(&ChatRequest::new(
        model, vec![Message::user("Tell a story.")],
    )).await?;
    while let Some(event) = stream.next().await {
        let chunk: ChatChunk = event?.json()?;
        for choice in chunk.choices {
            if let Some(Content::Text(text)) = choice.delta.content { print!("{text}"); }
        }
    }
    Ok(())
}
```

For OpenAI Chat use `ChatCompletionChunk` and `chat().stream()`. Groq Responses streams return event JSON instead of `ChatChunk`. Join streamed function argument fragments by output/call index before attempting JSON decoding.

## Resuming supported stored streams

OpenAI `responses().retrieve_stream(id, query)` supports provider query parameters such as `starting_after`. Gemini `interactions().resume_stream(id, query)` accepts `last_event_id`. Persist the relevant response/interaction ID and cursor. These methods initiate explicit requests; Prism never resumes or replays automatically.

## WebSocket entry points

| Provider API | Connect | Startup |
| --- | --- | --- |
| OpenAI Responses | `responses().connect()` | Send `response.create`; omit HTTP-only `stream` and `background` |
| OpenAI Realtime | `realtime_connect(model)` | Handle documented session and response events |
| OpenAI Live | `live_connect(&[])` | Send `session.start`; wait for `session.started` |
| Gemini Live | `live_connect(&setup)` | SDK sends `setup`; wait for `setupComplete` |
| Gemini ephemeral Live | `live_connect_ephemeral(&setup)` | Separate client whose credential is the short-lived token |

OpenAI's `websocket(path, query)` supports additional documented socket routes. The SDK supports JSON and raw frames, without audio device capture, playback, WebRTC, SIP, tool execution, or automatic reconnect. See the complete [OpenAI and Gemini socket examples](Examples).

## Concurrent send and receive

```rust
use prism_openai::{serde_json::json, Value, WebSocketSession};
use std::time::Duration;

async fn exchange(session: WebSocketSession) -> Result<(), Box<dyn std::error::Error>> {
    let (mut sender, mut receiver) = session.split();
    // Illustrative concurrent I/O; the caller has already completed protocol startup.
    let send = async {
        sender.send_json(&json!({"type": "response.create"})).await
    };
    let receive = async {
        tokio::time::timeout(Duration::from_secs(30), receiver.recv_json::<Value>()).await?
            .map_err(Box::<dyn std::error::Error>::from)
    };
    let (sent, received) = tokio::join!(send, receive);
    sent?;
    if let Some(event) = received? { println!("{event}"); }
    sender.close().await?;
    Ok(())
}
```

`recv_json()` returns `None` on a graceful close and skips non-data control frames. Raw frame methods and `into_inner()` are available for lower-level integrations. Read [Core API](Core-API) for exact signatures. Set an application idle deadline, reject incomplete workflows on early close, and bound any queues used between producer and consumer tasks.
