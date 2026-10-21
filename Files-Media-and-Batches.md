# Files, media, and batches

[Home](Home) · [Pagination and polling](Pagination-and-Polling) · [Examples](Examples)

All file APIs accept bytes; applications choose how to read files and manage memory. Upload and generation writes never retry automatically. Replace model and resource IDs with values from your account.

## OpenAI uploads and batches

```rust
use prism_openai::{serde_json::json, BatchRequest, Client, Value};

async fn submit_batch(client: &Client, model: &str) -> prism_openai::Result<String> {
    let row = json!({"custom_id":"request-1", "method":"POST", "url":"/v1/responses",
        "body":{"model":model, "input":"Summarize Rust ownership."}});
    let mut jsonl = prism_openai::serde_json::to_string(&row)?;
    jsonl.push('\n');
    let file = client.files().upload("requests.jsonl", jsonl.into_bytes(), "batch").await?;
    let request = BatchRequest::new(file.id, "/v1/responses");
    let batch: Value = client.batches().create(&request).await?;
    let id = batch["id"].as_str()
        .ok_or_else(|| prism_openai::Error::Protocol("missing batch ID".into()))?;
    Ok(id.to_owned())
}

async fn batch_state(client: &Client, id: &str) -> prism_openai::Result<Value> {
    client.batches().child(id).get(&[]).await
}
```

Poll until a documented terminal status. Only then read `output_file_id` / `error_file_id` and download bytes with `files().content(id)`. Input and output files remain separate resources; deleting a file is explicit. Groq follows the same upload-submit-poll-download pattern with typed `Batch` results and `batches().retrieve(id)`. The batch endpoint must match each row's URL.

## Groq uploads and batches

```rust
use prism_groq::{serde_json::json, BatchRequest, Client};

async fn submit_batch(client: &Client, model: &str) -> prism_groq::Result<String> {
    let row = json!({"custom_id":"one", "method":"POST", "url":"/v1/chat/completions",
        "body":{"model":model, "messages":[{"role":"user","content":"Hello"}]}});
    let mut jsonl = prism_groq::serde_json::to_string(&row)?;
    jsonl.push('\n');
    let file = client.files().upload("requests.jsonl", jsonl.into_bytes()).await?;
    let batch = client.batches().create(&BatchRequest::new(file.id, "/v1/chat/completions")).await?;
    Ok(batch.id)
}
```

Groq files default to purpose `batch`; `upload_for()` accepts a different purpose. `BatchItem::to_jsonl()` is also available for typed JSONL serialization. Use [Groq API](Groq-API) for file CRUD, list options, cancellation, and fine tuning.

## Gemini resumable uploads

```rust
use prism_gemini::{json, Client, UploadFileResponse};

async fn chunked_upload(client: &Client) -> prism_gemini::Result<()> {
    let session = client.files().start_upload(
        &json!({"file":{"displayName":"Notes"}}), "text/plain", 11,
    ).await?;
    client.files().upload_chunk(&session, 0, b"Hello ".to_vec(), false).await?;
    let final_response = client.files().upload_chunk(&session, 6, b"Rust!".to_vec(), true).await?;
    let uploaded: UploadFileResponse = final_response.json()?;
    println!("{}", uploaded.file.name);
    Ok(())
}
```

Use the convenience `upload(metadata, mime_type, bytes)` for an in-memory transfer. After interruption, call `query_upload(session)` and inspect `x-goog-upload-size-received` before choosing the next offset. Store resumable URLs securely; restore with `UploadSession::from_url()`. Poll file state before using asynchronously processed media. `cancel_upload()` cancels an unfinished transfer.

`file_search_stores()` and environment workspace uploads also use resumable sessions. Generated media is downloadable through `files().download(uri)` when the initial URI uses the configured origin. Redirects may cross origins with credentials and custom headers permanently removed. User-uploaded Gemini files generally are not downloadable.

## OpenAI audio

```rust
use prism_openai::{reqwest::multipart::{Form, Part}, Client, SpeechRequest};

async fn audio(client: &Client, stt_model: &str, tts_model: &str, voice: &str)
    -> Result<(), Box<dyn std::error::Error>>
{
    let transcript = client.audio().transcribe("sample.wav", std::fs::read("sample.wav")?, stt_model).await?;
    println!("{}", transcript.text);
    let speech = SpeechRequest::new(tts_model, "Hello from Rust", voice);
    std::fs::write("speech.mp3", client.audio().speech(&speech).await?)?;

    let form = Form::new().text("model", stt_model.to_owned()).text("response_format", "text")
        .part("file", Part::bytes(std::fs::read("sample.wav")?).file_name("sample.wav"));
    let text = client.audio().transcribe_bytes(form).await?;
    println!("{}", String::from_utf8(text)?);
    Ok(())
}
```

Use `translate()` / `translate_form()` for translation; bytes variants preserve text, SRT, or VTT output. Typed transcription methods expect JSON. `transcribe_stream(form)` requires `stream=true` and a supported model in the multipart form. Custom voice and voice-consent resources are available through `audio().voices()` / `voice_consents()`.

## Groq audio

```rust
use prism_groq::{AudioRequest, Client, SpeechRequest};

async fn audio(client: &Client, stt_model: &str, tts_model: &str, voice: &str)
    -> Result<(), Box<dyn std::error::Error>>
{
    let transcript = client.audio().transcribe(AudioRequest::file(
        stt_model, "sample.wav", std::fs::read("sample.wav")?,
    )).await?;
    println!("{}", transcript.text);
    let request = SpeechRequest::new(tts_model, "Hello", voice);
    std::fs::write("speech.wav", client.audio().speech(&request).await?)?;
    Ok(())
}
```

`AudioRequest::url()` accepts a remote source for the provider to fetch. Use `transcribe_bytes()` / `translate_bytes()` for text output. Set speech response format to match your chosen filename and enabled model.

## OpenAI images and embeddings

```rust
use prism_openai::{Client, EmbeddingRequest, ImageRequest};

async fn generate(client: &Client, embedding_model: &str, image_model: &str) -> prism_openai::Result<()> {
    let embedding = client.embeddings().create(&EmbeddingRequest::new(embedding_model, "Rust ownership")).await?;
    println!("{} vectors", embedding.data.len());
    let image = client.images().generate(&ImageRequest::new(image_model, "A friendly crab reading Rust code")).await?;
    println!("{} images", image.data.len());
    Ok(())
}
```

Images support JSON edits, multipart edits, variations, generation SSE, and multipart edit SSE. Forms accept masks, repeated image parts, and extra provider fields. Set `stream=true` yourself for multipart SSE. Image response entries preserve URL/base64 output; decode or download according to the selected model and response format. Video, multipart uploads, and container file contents use [advanced resources](Advanced-Resources).

## Gemini embeddings, predictions, and batch operations

`models().embed_content()` and `batch_embed_contents()` return vectors. `batch_generate_content()` and `async_batch_embed_content()` return operations; use `batches()` for batch lifecycle and `operations().get(name)` for supported operation families. `predict()` and `predict_long_running()` accept model-specific JSON for specialized image/video models. See [Gemini guide](Gemini-Guide), [Gemini API](Gemini-API), and [Advanced resources](Advanced-Resources) for full signatures and examples.
