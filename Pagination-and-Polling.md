# Pagination and polling

[Home](Home) · [Core API](Core-API) · [Files and batches](Files-Media-and-Batches)

Prism leaves list traversal and background-job polling to the application. Set a maximum number of pages or an overall deadline, retain cursors if work must resume later, and treat repeated cursors as protocol errors.

## OpenAI cursor pages

OpenAI lists expose `data`, `has_more`, and `last_id`. You can deserialize generic resource responses into the shared `Page<T>` type to use `next_after()`, which rejects `has_more=true` without a usable cursor.

```rust
use prism_ai_core::Page;
use prism_openai::{Client, Value};

async fn list_files(client: &Client) -> prism_openai::Result<()> {
    let mut query = vec![("limit".into(), "100".into())];
    let mut previous = None;
    for _ in 0..100 {
        let page: Page<Value> = client.files().resource().list(&query).await?;
        for file in &page.data { println!("{}", file["id"]); }
        let Some(after) = page.next_after()?.map(str::to_owned) else { return Ok(()); };
        if previous.as_ref() == Some(&after) {
            return Err(prism_openai::Error::Protocol("repeated pagination cursor".into()));
        }
        query.retain(|(key, _)| key != "after");
        query.push(("after".into(), after.clone()));
        previous = Some(after);
    }
    Err(prism_openai::Error::Protocol("page budget exhausted".into()))
}
```

Not every endpoint has identical pagination fields. Follow the endpoint's documented response and query contract; for example, do not assume a model list has file-list cursor semantics.

## Gemini page tokens

```rust
use prism_gemini::Client;

async fn list_models(client: &Client) -> prism_gemini::Result<()> {
    let mut query = vec![("pageSize".into(), "100".into())];
    let mut previous = None;
    for _ in 0..100 {
        let page = client.models().list(&query).await?;
        for model in page.models { println!("{}", model.name); }
        let Some(token) = page.next_page_token.filter(|s| !s.is_empty()) else { return Ok(()); };
        if previous.as_ref() == Some(&token) {
            return Err(prism_gemini::Error::Protocol("repeated page token".into()));
        }
        query.retain(|(key, _)| key != "pageToken");
        query.push(("pageToken".into(), token.clone()));
        previous = Some(token);
    }
    Err(prism_gemini::Error::Protocol("page budget exhausted".into()))
}
```

## Groq list options

```rust
use prism_groq::{Client, ListOptions};

async fn first_page(client: &Client) -> prism_groq::Result<()> {
    let mut options = ListOptions::default();
    options.limit = Some(20);
    let page = client.batches().list(&options).await?;
    for batch in &page.data { println!("{}: {}", batch.id, batch.status); }
    // If the response indicates more results, continue using last_id as after.
    options.after = page.last_id;
    Ok(())
}
```

Inspect the provider's pagination fields before requesting another page. Groq file lists also accept raw query pairs through `files().list_with()`.

## Poll a Gemini operation with a deadline

```rust
use prism_gemini::{Client, Operation};
use std::time::Duration;

async fn wait_for_operation(client: &Client, name: &str)
    -> Result<Operation, Box<dyn std::error::Error>>
{
    tokio::time::timeout(Duration::from_secs(300), async {
        loop {
            let operation = client.operations().get(name).await?;
            if operation.done {
                if operation.error.is_some() {
                    return Err(prism_gemini::Error::Protocol("operation failed; inspect its error details".into()));
                }
                return Ok(operation);
            }
            tokio::time::sleep(Duration::from_secs(2)).await;
        }
    }).await?.map_err(Into::into)
}
```

Use `batches().get(name)` for Gemini batch state where appropriate. Preserve the full returned resource name; operation names can be nested under models, stores, or generated files. OpenAI and Groq batch jobs return their own status strings and cancellation methods. An HTTP 200 response does not imply that an asynchronous job succeeded: inspect its terminal state and error payload before using output.
