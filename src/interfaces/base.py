from abc import ABC, abstractmethod
from typing import List, Optional
from src.models.core import Memory, Session

class MemoryBackend(ABC):
    @abstractmethod
    def initialize(self, config: dict) -> None:
        pass

    @abstractmethod
    def store(self, memory: Memory) -> str:
        pass

    @abstractmethod
    def search(self, query: str, limit: int = 10) -> List[Memory]:
        pass

class Connector(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    async def capture_session(self) -> List[Memory]:
        pass

    @abstractmethod
    async def inject_context(self, memories: List[Memory]) -> bool:
        pass
