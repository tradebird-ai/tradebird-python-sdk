from enum import StrEnum


class AgentKnowledgeResultFreshness(StrEnum):
    CURRENT = "current"
    NEWER_UPDATE_FAILED = "newer_update_failed"
    NEWER_UPDATE_PENDING = "newer_update_pending"
    NEWER_VERSION_AVAILABLE = "newer_version_available"

    def __str__(self) -> str:
        return str(self.value)
