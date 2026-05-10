from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Any, Optional

@dataclass
class Memory:
    id: str
    content: str
    type: str  # interaction, decision, preference, etc.
    entities: List[str] = field(default_factory=list)
    relations: List[Dict[str, str]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.now)

@dataclass
class Session:
    id: str
    tool: str
    start_time: datetime = field(default_factory=datetime.now)
    end_time: Optional[datetime] = None
    memories: List[str] = field(default_factory=list)  # IDs of memories created
    project: str = "default"

@dataclass
class UserProfile:
    id: str
    expertise: List[str] = field(default_factory=list)
    preferences: Dict[str, Any] = field(default_factory=dict)
    decisions: List[str] = field(default_factory=list)
    last_updated: datetime = field(default_factory=datetime.now)
