import sqlite3
import json
from typing import List
from src.interfaces.base import MemoryBackend
from src.models.core import Memory

class SQLiteBackend(MemoryBackend):
    def __init__(self, db_path: str = "gitmind.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS memories (
                    id TEXT PRIMARY KEY,
                    content TEXT,
                    type TEXT,
                    metadata TEXT,
                    timestamp TEXT
                )
            """)
            conn.execute("CREATE INDEX IF NOT EXISTS idx_content ON memories(content)")

    def initialize(self, config: dict):
        pass

    def store(self, memory: Memory) -> str:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO memories (id, content, type, metadata, timestamp) VALUES (?, ?, ?, ?, ?)",
                (memory.id, memory.content, memory.type, json.dumps(memory.metadata), memory.timestamp.isoformat())
            )
        return memory.id

    def search(self, query: str, limit: int = 10) -> List[Memory]:
        from datetime import datetime
        results = []
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT id, content, type, metadata, timestamp FROM memories WHERE content LIKE ? LIMIT ?",
                (f"%{query}%", limit)
            )
            for row in cursor:
                results.append(Memory(
                    id=row[0],
                    content=row[1],
                    type=row[2],
                    metadata=json.loads(row[3]),
                    timestamp=datetime.fromisoformat(row[4])
                ))
        return results
