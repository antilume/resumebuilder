import os
import json
import asyncio
from typing import Callable, Dict, List, Any

class ConfigManager:
    def __init__(self, config_path: str = "~/.gitmind/config.json"):
        self.config_path = os.path.expanduser(config_path)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {
            "memory": {"default": "graph"},
            "connectors": {},
            "llm": {"provider": "local"}
        }

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)

    def set(self, key: str, value: Any):
        self.config[key] = value
        self._save_config()

    def _save_config(self):
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=4)

class EventBus:
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = {}

    def subscribe(self, event_type: str, callback: Callable):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(callback)

    async def publish(self, event_type: str, data: Any):
        if event_type in self.subscribers:
            tasks = [callback(data) for callback in self.subscribers[event_type]]
            if tasks:
                await asyncio.gather(*tasks)
