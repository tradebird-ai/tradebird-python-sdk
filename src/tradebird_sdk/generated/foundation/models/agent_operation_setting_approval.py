from enum import StrEnum


class AgentOperationSettingApproval(StrEnum):
    POLICY = "policy"
    REQUIRED = "required"

    def __str__(self) -> str:
        return str(self.value)
