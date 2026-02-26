# Release Notes 2024

## v2.4.0 (December 2024)

- **RAG improvements**: New embedding model support (nomic-embed-text). Better chunking with markdown header splitting.
- **Performance**: RAG_SYSTEM_CONTEXT reduces follow-up latency by ~40% for document-heavy chats.
- **API**: New `POST /api/v1/knowledge/{id}/file/add` for programmatic document ingestion.

## v2.3.0 (September 2024)

- Added support for **PDF, DOCX, and Markdown** in document ingestion.
- Context length can now be configured per model (Admin → Models → Advanced).
- Bug fix: Fixed citation display when using multiple documents.

## v2.2.0 (June 2024)

- Initial RAG support for local documents.
- Workspace Documents UI.
- Embedding model selection in Admin → Settings → Documents.
