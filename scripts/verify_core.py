import asyncio
from src.core.backends.graph import KnowledgeGraphBackend
from src.core.memory_manager import MemoryManager
from src.core.context_engine import ContextEngine
from src.models.core import Memory

async def main():
    print("Verifying Knowledge Graph & Context Engine...")
    backend = KnowledgeGraphBackend()
    manager = MemoryManager(backend)
    engine = ContextEngine(manager)

    # Store some memories
    m1 = Memory(id="m1", content="User prefers Python for backend", type="preference", entities=["Python", "backend"])
    m2 = Memory(id="m2", content="Decision: Use SQLite for local storage", type="decision", entities=["SQLite", "storage"])

    manager.store(m1)
    manager.store(m2)

    # Retrieve context
    context = engine.assemble_context("storage")
    print(f"Context found: {len(context)} memories")

    prompt_fragment = engine.format_context_for_prompt(context)
    print("--- PROMPT FRAGMENT ---")
    print(prompt_fragment)
    print("-----------------------")

    # Check graph neighbors
    neighbors = backend.get_neighbors("m1")
    print(f"Neighbors of m1: {neighbors}")

    if "Python" in neighbors and "backend" in neighbors:
        print("Graph relations verified.")
    else:
        print("Graph relations failed.")

if __name__ == "__main__":
    asyncio.run(main())
