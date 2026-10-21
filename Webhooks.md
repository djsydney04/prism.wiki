# Webhooks

[Home](Home) · [OpenAI API](OpenAI-API) · [Gemini API](Gemini-API)

## Verify incoming OpenAI deliveries

Read the raw request body and the `webhook-id`, `webhook-timestamp`, and `webhook-signature` headers before parsing JSON. Verification uses constant-time HMAC checking and a timestamp window of 300 seconds by default. Changing JSON whitespace or reserializing the body before verification invalidates the signature.

```rust
use prism_openai::{reqwest::header::HeaderMap, Value};
use prism_openai::webhooks::{WebhookHeaders, WebhookResult, WebhookVerifier};
use std::time::Duration;

fn receive_webhook(secret: &str, raw_body: &[u8], headers: &HeaderMap)
    -> WebhookResult<(String, Value)>
{
    let verifier = WebhookVerifier::new(secret)?.with_tolerance(Duration::from_secs(300));
    let delivery = verifier.verify(raw_body, WebhookHeaders::from_headers(headers)?)?;
    let id = delivery.id().to_owned();
    let event: Value = delivery.json()?;
    // Before side effects, atomically claim this verified ID in durable storage.
    // Return the existing result for duplicates rather than processing twice.
    Ok((id, event))
}
```

Construct the verifier from your endpoint's signing secret, not the provider API key. `verify_at()` allows deterministic timestamps in tests. `unwrap()` verifies and deserializes in one call. `VerifiedWebhook` exposes the original body, delivery ID, timestamp, and JSON decoding. Errors distinguish invalid headers, invalid secrets/signatures, stale timestamps, clock problems, and JSON errors; see [OpenAI types](OpenAI-Types).

Timestamp verification limits replay age but does not deduplicate deliveries. Put the delivery ID in durable storage with a uniqueness constraint before processing. Use the original request bytes and adapt framework headers to the helper's expected values.

## Manage OpenAI webhook endpoints

```rust
use prism_openai::{Client, Value};

async fn registered_endpoints(client: &Client) -> prism_openai::Result<Value> {
    client.webhooks().list(&[]).await
}

async fn event_types(client: &Client) -> prism_openai::Result<Value> {
    client.webhook_event_types().list(&[]).await
}
```

Endpoint creation/update/deletion, test delivery, and secret rotation use `webhooks()` resources and provider-documented bodies/actions. Registration and incoming-delivery verification are separate operations.

## Gemini management

`webhooks()` exposes create, list, get, update, delete, ping, and rotate-signing-secret operations. Prism does not implement incoming Gemini webhook signature verification. Your receiving service must implement and test the provider's verification protocol before trusting a delivery. Do not reuse the OpenAI verifier for Gemini signatures.
