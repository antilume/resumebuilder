# ADR 002: Default Memory Backend

## Status
Accepted

## Context
GitMind requires a default memory architecture that supports complex relationship traversal and semantic search.

## Decision
- **Default Architecture**: Knowledge Graph.
- **Implementation**: A hybrid approach using `NetworkX` for graph structures and `SQLite` for persistent storage of nodes and edges.
- **Search**: Hybrid search (keyword via SQLite FTS5 + vector via local vector index).

## Consequences
- Supports complex context retrieval (e.g., "all decisions related to auth").
- Operates fully offline.
- Extensible via plugin interface.
