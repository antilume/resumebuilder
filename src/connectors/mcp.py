import asyncio
import logging
from typing import List
from src.interfaces.base import Connector
from src.models.core import Memory

logger = logging.getLogger(__name__)

class GenericMCPConnector(Connector):
    def __init__(self, server_url: str = None):
        self._name = "generic_mcp"
        self.server_url = server_url

    @property
    def name(self) -> str:
        return self._name

    async def capture_session(self) -> List[Memory]:
        # Mocking MCP capture
        logger.info("Capturing session via MCP...")
        return [
            Memory(id="mcp-1", content="Captured via MCP tool call", type="interaction")
        ]

    async def inject_context(self, memories: List[Memory]) -> bool:
        # Mocking MCP injection
        logger.info(f"Injecting {len(memories)} memories via MCP...")
        return True
