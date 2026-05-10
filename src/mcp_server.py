import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent, ImageContent, EmbeddedResource
from src.core.memory_manager import MemoryManager
from src.core.backends.graph import KnowledgeGraphBackend
from src.core.context_engine import ContextEngine

class GitMindMCPServer:
    def __init__(self):
        self.server = Server("gitmind")
        self.backend = KnowledgeGraphBackend()
        self.manager = MemoryManager(self.backend)
        self.engine = ContextEngine(self.manager)
        self._setup_tools()

    def _setup_tools(self):
        @self.server.list_tools()
        async def list_tools() -> list[Tool]:
            return [
                Tool(
                    name="get_context",
                    description="Retrieve relevant context from GitMind memory",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {"type": "string"},
                            "project": {"type": "string", "default": "default"}
                        },
                        "required": ["query"]
                    }
                )
            ]

        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict) -> list[TextContent]:
            if name == "get_context":
                query = arguments["query"]
                project = arguments.get("project", "default")
                memories = self.engine.assemble_context(query, project=project)
                content = self.engine.format_context_for_prompt(memories)
                return [TextContent(type="text", text=content)]
            raise ValueError(f"Tool not found: {name}")

    async def run(self):
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(read_stream, write_stream, self.server.create_initialization_options())

if __name__ == "__main__":
    # To run as a server:
    # server = GitMindMCPServer()
    # asyncio.run(server.run())
    pass
