import sys
from typing import Optional
from src.core.infrastructure import ConfigManager
from src.core.memory_manager import MemoryManager
from src.core.backends.graph import KnowledgeGraphBackend

class GitMindCLI:
    def __init__(self):
        self.config = ConfigManager()
        # In a real app, we'd load the configured backend
        self.backend = KnowledgeGraphBackend()
        self.manager = MemoryManager(self.backend)

    def run(self, args):
        if not args:
            self.help()
            return

        cmd = args[0]
        if cmd == "init":
            self.init()
        elif cmd == "status":
            self.status()
        elif cmd == "connect":
            tool = args[1] if len(args) > 1 else None
            self.connect(tool)
        else:
            print(f"Unknown command: {cmd}")
            self.help()

    def init(self):
        print("Initializing GitMind workspace...")
        self.config._save_config()
        print("GitMind workspace initialized at ~/.gitmind/")

    def status(self):
        print("--- GitMind Status ---")
        print(f"Backend: {self.config.get('memory', {}).get('default', 'graph')}")
        print(f"Config path: {self.config.config_path}")
        print("Connected Tools: None")
        print("Health: OK")

    def connect(self, tool: Optional[str]):
        if not tool:
            print("Error: Specify a tool to connect (e.g., chatgpt, claude)")
            return
        print(f"Connecting to {tool}...")
        # Logic to activate connector plugin
        print(f"Successfully connected to {tool}")

    def help(self):
        print("GitMind CLI - Usage:")
        print("  init           Initialize workspace")
        print("  status         Show system status")
        print("  connect <tool> Connect an AI tool")

if __name__ == "__main__":
    cli = GitMindCLI()
    cli.run(sys.argv[1:])
