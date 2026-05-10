import logging
from typing import List, Dict, Optional, Any
from src.interfaces.base import MemoryBackend
from src.models.core import Memory

logger = logging.getLogger(__name__)

class MemoryManager:
    def __init__(self, primary_backend: MemoryBackend):
        self.primary_backend = primary_backend
        self.backends: Dict[str, MemoryBackend] = {"primary": primary_backend}

    def store(self, memory: Memory) -> str:
        logger.info(f"Storing memory {memory.id}")
        return self.primary_backend.store(memory)

    def search(self, query: str, limit: int = 10) -> List[Memory]:
        logger.info(f"Searching memory for: {query}")
        return self.primary_backend.search(query, limit)

    def add_backend(self, name: str, backend: MemoryBackend):
        self.backends[name] = backend

    def switch_primary(self, name: str):
        if name in self.backends:
            self.primary_backend = self.backends[name]
        else:
            raise ValueError(f"Backend {name} not found")
