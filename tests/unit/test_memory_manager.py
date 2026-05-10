import unittest
from src.core.memory_manager import MemoryManager
from src.models.core import Memory
from src.interfaces.base import MemoryBackend

class MockBackend(MemoryBackend):
    def initialize(self, config: dict): pass
    def store(self, memory: Memory) -> str: return memory.id
    def search(self, query: str, limit: int = 10): return [Memory(id="found", content="found", type="test")]

class TestMemoryManager(unittest.TestCase):
    def test_store_memory(self):
        backend = MockBackend()
        manager = MemoryManager(backend)
        memory = Memory(id="1", content="test", type="test")
        result = manager.store(memory)
        self.assertEqual(result, "1")

    def test_search_memory(self):
        backend = MockBackend()
        manager = MemoryManager(backend)
        results = manager.search("test")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].id, "found")

if __name__ == "__main__":
    unittest.main()
