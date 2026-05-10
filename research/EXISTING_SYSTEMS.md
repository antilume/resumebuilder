# Existing Systems & Partial Solutions Analysis

## 1. Cavemem (Caveman Ecosystem)
- **Problem Solved**: Cross-agent persistent memory.
- **Architecture**: Hooks at session boundaries, "caveman grammar" compression, SQLite + FTS5 storage. Local-first.
- **Connectivity**: MCP tools (`search`, `timeline`, `get_observations`).
- **Limitations**: Focused on session history and observations. May not handle full tool state (plugins, config) as deeply as GitMind aims.

## 2. Dropstone IDE
- **Problem Solved**: Collaborative AI workspace with persistent knowledge graph.
- **Architecture**: Recursive swarms, persistent knowledge graph of patterns and decisions.
- **Limitations**: It's a full IDE. GitMind is the *layer* that works *across* IDEs and tools.

## 3. JCode
- **Problem Solved**: High-performance, resource-efficient agent harness.
- **Architecture**: Optimized for RAM and boot time. Local embeddings.
- **Limitations**: Focused on performance and Java (some versions), primarily a harness rather than a universal memory layer.

## 4. OpenClaw
- **Problem Solved**: Personal AI assistant that does things.
- **Architecture**: Autonomous agent executing tasks via LLMs, messaging UI.
- **Limitations**: Can be "fiddly" to set up, focus is on general assistance rather than developer-specific context persistence.

## 5. Google Antigravity
- **Problem Solved**: Agentic development platform with "Mission Control".
- **Architecture**: Editor view + Manager surface for orchestrating agents.
- **Limitations**: Likely cloud-heavy/Google-ecosystem locked (public preview).

## 6. Manus
- **Problem Solved**: Autonomous task execution (web research, deployment).
- **Architecture**: AI-powered project discovery and deployment.
- **Limitations**: Focused on deployment and research tasks rather than persistent developer context.

## 7. LightRAG / GraphRAG
- **Problem Solved**: Enhanced retrieval via knowledge graphs.
- **Architecture**: Combines vector search with graph relationships.
- **Limitations**: Libraries/frameworks, not an end-user tool for cross-platform memory.

## GitMind Differentiation
GitMind will avoid the "IDE-lock" of Dropstone, the "session-only" focus of Cavemem, and the "cloud-dependency" of Antigravity. It will be the "connective tissue" (MCP-first, Python-core) that works across all these tools.
