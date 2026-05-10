from datetime import datetime
from src.models.core import UserProfile, Memory

class UserProfileEngine:
    def __init__(self, profile_id: str = "default_user"):
        self.profile = UserProfile(id=profile_id)

    def evolve_from_memory(self, memory: Memory):
        # Very basic extraction logic
        # Production would use an Interaction Analyzer with NLP/LLM
        if memory.type == "preference":
            self.profile.preferences[memory.id] = memory.content
        elif memory.type == "decision":
            self.profile.decisions.append(memory.content)

        for entity in memory.entities:
            if entity not in self.profile.expertise:
                self.profile.expertise.append(entity)

        self.profile.last_updated = datetime.now()

    def get_profile_summary(self) -> str:
        return f"User Profile: {self.profile.id}\nExpertise: {', '.join(self.profile.expertise)}\nDecisions: {len(self.profile.decisions)}\nPreferences: {len(self.profile.preferences)}"
