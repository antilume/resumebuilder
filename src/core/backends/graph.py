import networkx as nx
from typing import List
from src.interfaces.base import MemoryBackend
from src.models.core import Memory

class KnowledgeGraphBackend(MemoryBackend):
    def __init__(self):
        self.graph = nx.MultiDiGraph()
        self.memories = {}

    def initialize(self, config: dict):
        pass

    def store(self, memory: Memory) -> str:
        self.memories[memory.id] = memory
        self.graph.add_node(memory.id, **memory.metadata)

        for entity in memory.entities:
            if not self.graph.has_node(entity):
                self.graph.add_node(entity, type="entity")
            self.graph.add_edge(memory.id, entity, relation="mentions")

        for rel in memory.relations:
            source = rel.get("source")
            target = rel.get("target")
            r_type = rel.get("type", "related_to")
            if source and target:
                if not self.graph.has_node(source): self.graph.add_node(source)
                if not self.graph.has_node(target): self.graph.add_node(target)
                self.graph.add_edge(source, target, relation=r_type)

        return memory.id

    def search(self, query: str, limit: int = 10) -> List[Memory]:
        # Simple keyword search over content for now
        # Production would use vector search or more complex graph traversal
        results = []
        for m in self.memories.values():
            if query.lower() in m.content.lower():
                results.append(m)
        return results[:limit]

    def get_neighbors(self, memory_id: str) -> List[str]:
        if memory_id in self.graph:
            return list(self.graph.neighbors(memory_id))
        return []
