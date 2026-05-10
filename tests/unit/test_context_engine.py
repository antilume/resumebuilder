import unittest
from src.core.context_engine import ContextEngine
from src.core.memory_manager import MemoryManager
from src.models.core import Memory
from src.interfaces.base import MemoryBackend

class MockBackend(MemoryBackend):
    def initialize(self, config: dict): pass
    def store(self, memory: Memory) -> str: return memory.id
    def search(self, query: str, limit: int = 10):
        if "hit" in query:
            return [Memory(id="1", content="hit content", type="test")]
        return []

class TestContextEngine(unittest.TestCase):
    def test_assemble_context(self):
        backend = MockBackend()
        manager = MemoryManager(backend)
        engine = ContextEngine(manager)

        ctx = engine.assemble_context("hit")
        self.assertEqual(len(ctx), 1)
        self.assertEqual(ctx[0].content, "hit content")

    def test_format_context(self):
        backend = MockBackend()
        manager = MemoryManager(backend)
        engine = ContextEngine(manager)
        memories = [Memory(id="1", content="test context", type="test")]
        formatted = engine.format_context_for_prompt(memories)
        self.assertIn("test context", formatted)
        self.assertIn("GitMind Memory", formatted)

if __name__ == "__main__":
    unittest.main()
