import asyncio
from src.core.backends.sqlite import SQLiteBackend
from src.connectors.mcp import GenericMCPConnector
from src.models.core import Memory

async def main():
    print("Verifying SQLite Backend & Generic MCP Connector...")

    # Verify SQLite
    sqlite = SQLiteBackend(db_path="test_gitmind.db")
    m = Memory(id="sqlite-1", content="Persisted in SQLite", type="test")
    sqlite.store(m)

    results = sqlite.search("Persisted")
    print(f"SQLite search found: {len(results)} results")
    if results and results[0].id == "sqlite-1":
        print("SQLite storage verified.")

    # Verify MCP Connector
    mcp = GenericMCPConnector()
    captured = await mcp.capture_session()
    print(f"Captured {len(captured)} memories from MCP")

    injected = await mcp.inject_context(captured)
    if injected:
        print("MCP injection verified (mocked).")

if __name__ == "__main__":
    asyncio.run(main())
