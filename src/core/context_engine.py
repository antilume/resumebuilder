from typing import List
from src.models.core import Memory
from src.core.memory_manager import MemoryManager

class ContextEngine:
    def __init__(self, memory_manager: MemoryManager):
        self.memory_manager = memory_manager

    def assemble_context(self, query: str, project: str = "default", limit: int = 5) -> List[Memory]:
        # Search for relevant memories
        memories = self.memory_manager.search(query, limit=limit)

        # Filter by project if needed (simple implementation)
        project_memories = [m for m in memories if m.metadata.get("project", "default") == project]

        return project_memories

    def format_context_for_prompt(self, memories: List[Memory]) -> str:
        if not memories:
            return "No relevant context found."

        header = "Relevant Context from GitMind Memory:\n"
        body = ""
        for m in memories:
            body += f"- [{m.timestamp.isoformat()}] {m.type}: {m.content}\n"
        return header + body
