import unittest
import asyncio
from src.core.backends.graph import KnowledgeGraphBackend
from src.core.memory_manager import MemoryManager
from src.core.context_engine import ContextEngine
from src.connectors.mcp import GenericMCPConnector
from src.models.core import Memory

class TestEndToEnd(unittest.TestCase):
    def test_capture_to_inject_flow(self):
        # Using loop since async test
        loop = asyncio.get_event_loop()
        loop.run_until_complete(self.async_test())

    async def async_test(self):
        backend = KnowledgeGraphBackend()
        manager = MemoryManager(backend)
        engine = ContextEngine(manager)
        connector = GenericMCPConnector()

        # 1. Capture from tool
        memories = await connector.capture_session()
        self.assertEqual(len(memories), 1)

        # 2. Store in GitMind
        for m in memories:
            manager.store(m)

        # 3. Assemble context for another tool
        context = engine.assemble_context("MCP")
        self.assertEqual(len(context), 1)

        # 4. Inject into another tool
        success = await connector.inject_context(context)
        self.assertTrue(success)

if __name__ == "__main__":
    unittest.main()
