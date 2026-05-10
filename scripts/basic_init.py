import asyncio
from src.core.memory_manager import MemoryManager
from src.core.infrastructure import ConfigManager, EventBus
from src.models.core import Memory
from src.interfaces.base import MemoryBackend

class MockBackend(MemoryBackend):
    def initialize(self, config: dict): pass
    def store(self, memory: Memory) -> str: return memory.id
    def search(self, query: str, limit: int = 10): return []

async def main():
    print("Testing Base Components...")
    config = ConfigManager(config_path="./test_config.json")
    bus = EventBus()
    backend = MockBackend()
    manager = MemoryManager(backend)

    memory = Memory(id="test-1", content="Hello GitMind", type="interaction")
    manager.store(memory)
    print(f"Stored memory: {memory.id}")

    config.set("test_key", "test_value")
    print(f"Config set: {config.get('test_key')}")

    async def on_event(data): print(f"Received event: {data}")
    bus.subscribe("test_event", on_event)
    await bus.publish("test_event", "Hello Event Bus")

    print("Initialization success.")

if __name__ == "__main__":
    asyncio.run(main())
