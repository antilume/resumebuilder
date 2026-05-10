# Memory Architecture Research

## Candidates
- **Mem0**: Personalization + institutional memory. Uses vector + graph. High star count.
- **Cognee**: Institutional memory focus, KG + Vector.
- **LightRAG / GraphRAG**: Deep graph retrieval libraries.
- **Zep / Graphiti**: Temporal Knowledge Graph.

## Selection for GitMind
- **Default Backend**: **Cognee** or a custom wrapper around **NetworkX** for the pure-Python Knowledge Graph requirement.
- **Evolution**: **Mem0**-like approach for user profile and preference extraction.
- **Local Storage**: SQLite for relational data, local vector DB (e.g., Chroma or FAISS) for RAG.

## Decision:
We will implement a unified `MemoryBackend` interface that can wrap these. The default will be a Python-native implementation using `NetworkX` for the graph and `SQLite` for persistence, ensuring zero external dependencies.
