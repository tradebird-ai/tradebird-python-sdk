from enum import StrEnum


class AgentOperationSettingEffect(StrEnum):
    READ = "read"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
