# Prism Rust AI SDKs

Independent, unofficial async Rust SDKs for OpenAI, the Gemini Developer API, and Groq. Requires Rust 1.88+ and Tokio.

## Start here

1. [Getting started](Getting-Started): installation, credentials, and your first request.
2. Choose a provider: [OpenAI](OpenAI-Guide), [Gemini](Gemini-Guide), or [Groq](Groq-Guide).
3. Follow the [examples cookbook](Examples) for streaming, tools, files, batches, and WebSockets.

## Documentation

| Topic | Guide | API reference | Coverage |
| --- | --- | --- | --- |
| OpenAI | [Usage guide](OpenAI-Guide) | [Methods and types](OpenAI-API) | [Coverage matrix](OpenAI-Coverage) |
| Gemini | [Usage guide](Gemini-Guide) | [Methods and types](Gemini-API) | [Coverage matrix](Gemini-Coverage) |
| Groq | [Usage guide](Groq-Guide) | [Methods and types](Groq-API) | [Coverage matrix](Groq-Coverage) |
| Shared core | [Configuration and transport](Configuration) | [Methods and types](Core-API) | [Transport and TLS](Core-Guide) |

- [Streaming and WebSockets](Streaming-and-WebSockets)
- [Tools and structured output](Tools-and-Structured-Output)
- [Files, audio, images, and batches](Files-Media-and-Batches)
- [Advanced resource recipes](Advanced-Resources)
- [Pagination and polling](Pagination-and-Polling)
- [Errors and troubleshooting](Troubleshooting)
- [Webhooks](Webhooks)
- [Core transport examples](Core-Transport)
- [Testing and contributing](Testing-and-Contributing)
- [Releasing](Releasing), [release notes](Release-Notes), and [changelog](Changelog)
- [Security policy](Security)
- [Documentation version](Documentation-Version) and [wiki maintenance](Wiki-Maintenance)

## About these docs

The wiki documents Prism's implemented SDK surface. Typed APIs cover common workflows; authenticated resource handles and JSON cover advanced APIs. Provider availability, permissions, and model capabilities remain account dependent. Examples using API keys make real requests; offline compilation and mock tests do not establish live API compatibility.

[Source repository](https://github.com/djsydney04/prism) · MIT OR Apache-2.0
