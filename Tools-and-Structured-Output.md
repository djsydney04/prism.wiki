# Tools and structured output

[Home](Home) · [OpenAI types](OpenAI-Types) · [Gemini types](Gemini-Types) · [Groq types](Groq-Types)

Tools are request/response data. Prism never invokes functions on your behalf. A tool loop needs three steps: declare a schema, validate and authorize a returned call, and send the result using the provider's call identifier. Use a model that supports the selected capability.

## OpenAI Responses function round trip

```rust
use prism_openai::{serde_json::json, Client};

async fn tool_round_trip(client: &Client, model: &str) -> prism_openai::Result<()> {
    let first = client.responses().create_json(&json!({
        "model": model,
        "input": "What is the weather in Paris?",
        "store": true,
        "tools": [{"type":"function", "name":"weather", "description":"Read demo weather",
            "parameters":{"type":"object", "properties":{"city":{"type":"string"}},
                "required":["city"], "additionalProperties":false}, "strict":true}]
    })).await?;
    let mut results = Vec::new();
    for item in &first.output {
        if item["type"] != "function_call" { continue; }
        let args: prism_openai::Value = prism_openai::serde_json::from_str(
            item["arguments"].as_str().unwrap_or("{}"),
        )?;
        // This example authorizes one deterministic demo lookup only.
        if item["name"] != "weather" || args["city"] != "Paris" {
            return Err(prism_openai::Error::Protocol("unexpected tool call".into()));
        }
        let call_id = item["call_id"].as_str()
            .ok_or_else(|| prism_openai::Error::Protocol("missing call_id".into()))?;
        results.push(json!({"type":"function_call_output", "call_id":call_id,
            "output": "Demo data: Paris is 18 C."}));
    }
    if results.is_empty() { println!("{}", first.output_text()); return Ok(()); }
    let next = client.responses().create_json(&json!({
        "model": model, "previous_response_id": first.id, "input": results
    })).await?;
    println!("{}", next.output_text());
    Ok(())
}
```

Production applications should keep a bounded loop for additional tool rounds, handle incomplete or failed responses, and preserve returned state as required by the selected model. For Chat Completions, append the returned assistant message followed by `ChatMessage::tool(call_id, result)` messages.

## Gemini tools and result messages

Gemini `generateContent` accepts `tools[].functionDeclarations`. Function calls are available from `GenerateContentResponse::function_calls()`. Preserve the original model content when appending a turn so thought signatures and other returned fields survive.

```rust
use prism_gemini::{json, Client};

async fn tool_round_trip(client: &Client, model: &str) -> prism_gemini::Result<()> {
    let user = json!({"role":"user", "parts":[{"text":"What is the weather in Paris?"}]});
    let tools = json!([{"functionDeclarations":[{"name":"weather",
        "description":"Read demo weather", "parameters":{"type":"OBJECT",
            "properties":{"city":{"type":"STRING"}}, "required":["city"]}}]}]);
    let first = client.models().generate_content(model, &json!({
        "contents":[user.clone()], "tools":tools.clone()
    })).await?;
    let mut results = Vec::new();
    for call in first.function_calls() {
        if call.name != "weather" || call.args["city"] != "Paris" {
            return Err(prism_gemini::Error::Protocol("unexpected tool call".into()));
        }
        let mut result = json!({"name":call.name, "response":{"text":"Demo data: Paris is 18 C."}});
        // Forward a provider-issued call ID if this protocol/model returns one.
        let call_json = prism_gemini::serde_json::to_value(call)?;
        if let Some(id) = call_json.get("id") { result["id"] = id.clone(); }
        results.push(json!({"functionResponse":result}));
    }
    if results.is_empty() { println!("{}", first.text()); return Ok(()); }
    let content = first.candidates.first().and_then(|c| c.content.as_ref())
        .ok_or_else(|| prism_gemini::Error::Protocol("missing model content".into()))?;
    let next = client.models().generate_content(model, &json!({
        "contents":[user, content, {"role":"user", "parts":results}], "tools":tools
    })).await?;
    println!("{}", next.text());
    Ok(())
}
```

Interactions use their own snake_case wire format and previous-interaction IDs; do not send `generateContent`'s camelCase payload unchanged to that API. See the [Gemini guide](Gemini-Guide).

## Groq tools

```rust
use prism_groq::{serde_json::json, ChatRequest, Client, Message, Tool};

async fn request_tool(client: &Client, model: &str) -> prism_groq::Result<()> {
    let mut request = ChatRequest::new(model, vec![Message::user("Look up item A.")]);
    request.tools = Some(vec![Tool::function("lookup", json!({
        "type":"object", "properties":{"id":{"type":"string"}},
        "required":["id"], "additionalProperties":false
    }))]);
    let response = client.chat().create(&request).await?;
    // Inspect each assistant message's tool_calls, validate arguments, and append
    // the assistant message plus Message::tool(call_id, result) for another turn.
    for choice in response.choices { println!("{:?}", choice.message.tool_calls); }
    Ok(())
}
```

Groq tool call schemas and argument types are listed in [Groq types](Groq-Types). Streaming arguments arrive in fragments; collect by tool-call index, then parse and validate the completed JSON.

## Structured JSON output

Request a schema using the provider's supported format and deserialize the returned text into your own type. A schema request does not remove the need to handle refusals, truncation, or invalid/incomplete output.

```rust
use prism_openai::{serde_json::json, Client};

async fn structured(client: &Client, model: &str) -> prism_openai::Result<()> {
    let response = client.responses().create_json(&json!({
        "model":model, "input":"Return a greeting.",
        "text":{"format":{"type":"json_schema", "name":"greeting", "strict":true,
            "schema":{"type":"object", "properties":{"message":{"type":"string"}},
                "required":["message"], "additionalProperties":false}}}
    })).await?;
    let object: prism_openai::Value = prism_openai::serde_json::from_str(&response.output_text())?;
    println!("{}", object["message"]);
    Ok(())
}
```

For OpenAI Chat, set `ChatCompletionRequest.response_format`. Groq offers `ResponseFormat::json_object()` and `ResponseFormat::json_schema(name, schema, strict)`. Gemini accepts schema fields under `generationConfig`, such as `responseMimeType: "application/json"` and `responseSchema`, when supported by the chosen model. Typed request extension maps or arbitrary JSON can represent provider additions.
