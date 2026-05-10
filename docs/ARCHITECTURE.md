# GitMind Architecture

## Core Engine
- **Memory Manager**: Orchestrates multiple storage backends.
- **Context Engine**: Retrieves and ranks relevant memories for prompt injection.
- **Event Bus**: Async internal communication.

## Backends
- **Knowledge Graph**: Default. Uses NetworkX and SQLite.
- **SQLite**: Relational storage for sessions and metadata.

## Connectors
- **MCP Connector**: Universal integration via Model Context Protocol.
- **Generic Interface**: For future tool-specific plugins.

## Evolution
- **User Profile Engine**: Learns expertise and preferences from interaction history.
