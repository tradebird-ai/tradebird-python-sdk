from enum import StrEnum


class AgentCodeArtifactExecution(StrEnum):
    AGENT_CODE_ARTIFACT_EXECUTION_MANAGED = "managed"
    AGENT_CODE_ARTIFACT_EXECUTION_PRIVATE = "private"

    def __str__(self) -> str:
        return str(self.value)
