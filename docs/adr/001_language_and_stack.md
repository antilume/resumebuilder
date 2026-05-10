# ADR 001: Language and Core Stack

## Status
Accepted

## Context
GitMind needs to be a production-grade, local-first platform for AI context management. It must be easy to distribute and run cross-platform.

## Decision
- **Language**: Python 3.12+ (primary for core logic, scripts, and MCP server).
- **CLI**: `Typer` (for high-quality CLI experience).
- **API**: `FastAPI` (for the REST API and OpenAPI support).
- **Storage**: `SQLite` (relational) + `NetworkX` (graph) + `Chromadb` (vector/RAG).
- **Connectivity**: `mcp` Python SDK for MCP server/client.
- **Packaging**: `uv` or `poetry` for dependency management, `PyInstaller` for standalone binaries.

## Consequences
- High development velocity due to Python's ecosystem.
- Easy integration with existing AI/NLP libraries.
- Standardized tool integration via MCP.
