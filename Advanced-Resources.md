# Advanced resource recipes

[Home](Home) · [OpenAI coverage](OpenAI-Coverage) · [Gemini coverage](Gemini-Coverage) · [Groq coverage](Groq-Coverage)

Named typed methods are convenient for common requests. `Resource` and low-level transport methods handle additional APIs, schemas, and newly introduced parameters. These recipes demonstrate SDK request construction; beta API access and full request bodies depend on your provider account and current provider schema.

## Resource conventions

| Method | HTTP operation |
| --- | --- |
| `get(query)` / `list(query)` | GET |
| `create(body)` | POST |
| `update(body)` | POST; this is not PATCH |
| `patch(body)` | PATCH |
| `delete()` | DELETE |
| `request(method, query, body)` | Explicit verb and query |
| `multipart(form)` | Multipart POST |
| `stream(body)` | SSE POST; supply endpoint-specific streaming fields |

`child(id)` encodes one opaque segment. Use separate `child()` calls for nested paths; passing `"id/items"` as one child encodes the slash. `action(name)` appends a segment just like `child()`. It does not implement Gemini's colon-action naming convention. Pass query pairs separately instead of embedding `?` in a path.

```rust
use prism_openai::{serde_json::json, Client, Method, Value};

async fn resource_basics(client: &Client, conversation_id: &str, body: &Value)
    -> prism_openai::Result<()>
{
    let _: Value = client.conversations().child(conversation_id).child("items")
        .list(&[("limit".into(), "20".into())]).await?;
    let _: Value = client.conversations().child(conversation_id).update(
        &json!({"metadata":{"label":"example"}}),
    ).await?;
    // Explicit methods cover endpoints whose documented method is PUT or PATCH.
    let _: Value = client.resource("YOUR_DOCUMENTED_ENDPOINT")
        .request(Method::PATCH, &[], Some(body)).await?;
    Ok(())
}
```

Use `Value` as the response type for schema-free operations. Empty successful responses decode as JSON null; a response type expecting an object will not accept null. A helper accepting `body: &Value` below expects a fully populated provider request supplied by the calling application.

## OpenAI conversations, vector search, and evals

```rust
use prism_openai::{serde_json::json, Client, Value};

async fn conversation(client: &Client) -> prism_openai::Result<Value> {
    client.conversations().create(&json!({"metadata":{"project":"demo"}})).await
}

async fn vector_search(client: &Client, store_id: &str, query: &str) -> prism_openai::Result<Value> {
    client.vector_stores().child(store_id).action("search").create(&json!({"query":query})).await
}

async fn eval_run(client: &Client, eval_id: &str, body: &Value) -> prism_openai::Result<Value> {
    client.evals().child(eval_id).child("runs").create(body).await
}
```

## OpenAI fine tuning, graders, moderation, and models

```rust
use prism_openai::{serde_json::json, Client, ModerationRequest, Value};

async fn fine_tune(client: &Client, model: &str, training_file: &str) -> prism_openai::Result<Value> {
    client.fine_tuning_jobs().create(&json!({"model":model, "training_file":training_file})).await
}

async fn run_grader(client: &Client, body: &Value) -> prism_openai::Result<Value> {
    client.graders().action("run").create(body).await
}

async fn discover_and_moderate(client: &Client, moderation_model: &str) -> prism_openai::Result<()> {
    let _: Value = client.models().list(&[]).await?;
    let mut request = ModerationRequest::new("Text to classify");
    request.model = Some(moderation_model.to_owned());
    let result = client.moderations().create(&request).await?;
    println!("{:?}", result);
    Ok(())
}
```

Fine-tuning job actions use `fine_tuning_jobs().child(job_id).action("cancel")`, `pause`, or `resume` with `create(&json!({}))`. Events/checkpoints use nested `child()` resources. Checkpoint permissions are reachable from `fine_tuning_checkpoints()`.

## OpenAI remaining resource families

Each named accessor below returns a fully authenticated `Resource`. Use the verb table above for each provider-documented operation and the [OpenAI API reference](OpenAI-API) for accessor signatures.

| Family | Example operation |
| --- | --- |
| Upload sessions | `uploads().create(body)`; then `child(id).child("parts").multipart(form)`; `action("complete").create(body)` |
| Containers | `containers().create(body)`; `child(id).child("files").multipart(form)` |
| Vector-store files | `vector_stores().child(id).child("files").create(body)` |
| Vector-store file batches | `vector_stores().child(id).child("file_batches").create(body)` |
| Realtime client secrets | `realtime().child("client_secrets").create(body)` |
| Live sessions | `live().child("sessions").create(body)`; session actions via `child(id).action(...)` |
| Agents | `agents().create(body)`; nested `environments`, `templates`, and `sessions` via `child()` |
| Vaults | `vaults().list(&[])`; credentials via `child(id).child("credentials")` |
| Skills | `skills().multipart(form)`; versions via `child(id).child("versions")` |
| Webhook endpoints | `webhooks().create(body)`; event kinds via `webhook_event_types().list(&[])` |
| Decisions | `decisions().create(body)` |
| Safety | `safety().child("alerts").list(&[])`; cases via `child("cases")` |
| Content provenance | `content_provenance_checks().create(body)` |
| Video | `videos().multipart(form)`; lifecycle and subresources via `child(id)` |
| ChatKit | `chatkit().child("sessions").create(body)`; threads via `child("threads")` |
| Organization | `organization().child("projects").list(&[])`; appropriate Admin API key required |
| Legacy completions | `completions().create(body)` |
| Legacy assistants | `assistants().list(&[])`; required beta headers belong in Config |
| Legacy threads | `threads().create(body)`; nested messages/runs via `child()` |

Example helper for creation on any of these resources:

```rust
use prism_openai::{Client, Value};

async fn create_agent(client: &Client, body: &Value) -> prism_openai::Result<Value> {
    client.agents().create(body).await
}

async fn create_webhook(client: &Client, body: &Value) -> prism_openai::Result<Value> {
    client.webhooks().create(body).await
}
```

## Binary, multipart, and raw HTTP

```rust
use prism_openai::{reqwest::multipart::{Form, Part}, Client, Method, Value};

async fn upload_part(client: &Client, upload_id: &str, bytes: Vec<u8>) -> prism_openai::Result<Value> {
    client.uploads().child(upload_id).child("parts").multipart(
        Form::new().part("data", Part::bytes(bytes).file_name("part.bin")),
    ).await
}

async fn container_file(client: &Client, container_id: &str, file_id: &str) -> prism_openai::Result<Vec<u8>> {
    let resource = client.containers().child(container_id).child("files").child(file_id).child("content");
    client.http().bytes(Method::GET, resource.path(), &[], None).await
}

async fn negotiate_sdp(client: &Client, sdp: Vec<u8>) -> prism_openai::Result<()> {
    let response = client.http().raw(Method::POST, "realtime/calls", &[],
        &[("content-type".into(), "application/sdp".into())], sdp).await?;
    println!("status={}, location={:?}", response.status, response.headers.get("location"));
    Ok(())
}
```

Raw HTTP exposes response status, headers, and bytes. It does not create a WebRTC peer connection or media loop. Use `http().multipart_bytes()` for non-JSON multipart output and `http().multipart_stream()` for multipart SSE.

## Gemini caching, embeddings, and predictions

```rust
use prism_gemini::{json, Client, Value};

async fn update_cache(client: &Client, name: &str) -> prism_gemini::Result<Value> {
    client.cached_contents().update(name, &json!({"ttl":"3600s"}),
        &[("updateMask".into(), "ttl".into())]).await
}

async fn embedding(client: &Client, model: &str) -> prism_gemini::Result<()> {
    let result = client.models().embed_content(model, &json!({
        "content":{"parts":[{"text":"A document about Rust"}]}, "taskType":"RETRIEVAL_DOCUMENT"
    })).await?;
    println!("{} dimensions", result.embedding.values.len());
    Ok(())
}

async fn prediction(client: &Client, model: &str, body: &Value) -> prism_gemini::Result<Value> {
    client.models().predict(model, body).await
}
```

`cached_contents().create()` takes model, content, and TTL/expiry configuration; the returned name can be supplied as `cachedContent` to generation. `predict_long_running()` returns an operation for asynchronous specialized generation. `models().count_tokens()` accepts the corresponding token-count request body.

## Gemini file search

```rust
use prism_gemini::{json, Client, Value};

async fn search_upload(client: &Client, bytes: Vec<u8>) -> prism_gemini::Result<()> {
    let store = client.file_search_stores().create(&json!({"displayName":"Rust notes"})).await?;
    let name = store["name"].as_str()
        .ok_or_else(|| prism_gemini::Error::Protocol("missing store name".into()))?;
    let operation = client.file_search_stores().upload(name, &json!({"displayName":"Notes"}),
        "text/plain", bytes).await?;
    println!("{}", operation.name);
    Ok(())
}

async fn documents(client: &Client, store: &str) -> prism_gemini::Result<Value> {
    client.file_search_stores().list_documents(store, &[]).await
}
```

Wait for the upload operation to finish before querying the store with a compatible generation tool. `import_file()` imports an already uploaded file. Document methods require full nested resource names; deletion exposes an explicit `force` flag.

## Gemini management APIs

```rust
use prism_gemini::{Client, Value};

async fn create_agent(client: &Client, body: &Value) -> prism_gemini::Result<Value> {
    client.agents().create(body).await
}

async fn update_webhook(client: &Client, id: &str, body: &Value) -> prism_gemini::Result<Value> {
    client.webhooks().update(id, body, &[]).await
}

async fn run_trigger(client: &Client, id: &str, body: &Value) -> prism_gemini::Result<Value> {
    client.triggers().run(id, body).await
}
```

| Accessor | Named operations |
| --- | --- |
| `agents()` | create, list, get, delete |
| `webhooks()` | create, list, get, update, delete, ping, rotate_signing_secret |
| `triggers()` | create, list, get, update, delete, run, executions |
| `environments()` | create, list, get, delete, files, start_file_upload |
| `voices()` | create, list, get, delete |
| `credentials()` | create, list, get, update, delete |
| `create_auth_token(body)` | Mint constrained Live authentication tokens |

Each body-taking method accepts serializable data; pass complete provider schemas for the selected API. `resource("/v1beta/...")` and `transport()` expose further methods, including available stable `/v1/` and legacy paths. The SDK does not supply OAuth acquisition/refresh, Vertex AI routing, or incoming Gemini webhook verification.

## Groq discovery, fine tuning, and custom schemas

```rust
use prism_groq::{Client, FineTuningRequest, Value};

async fn fine_tune(client: &Client, request: &FineTuningRequest) -> prism_groq::Result<()> {
    let result = client.fine_tunings().create(request).await?;
    println!("{:?}", result);
    Ok(())
}

async fn models(client: &Client) -> prism_groq::Result<()> {
    let models = client.models().list().await?;
    for model in models.data { println!("{}", model.id); }
    Ok(())
}

async fn custom_chat(client: &Client, body: &Value) -> prism_groq::Result<Value> {
    client.chat().create_with(body).await
}
```

Fine tuning uses the native `v1/fine_tunings` route and requires closed-beta account access. The inference methods add `openai/v1` to the configured base. Generic Groq resource paths therefore include that prefix, for example `resource("openai/v1/models")`. `responses().create_with()` offers the same custom schema path as chat. Prism supplies Groq Responses creation and SSE; it does not invent response retrieval or deletion methods.
