from enum import StrEnum


class ConnectionActionDefinitionSupport(StrEnum):
    AVAILABLE = "available"
    REQUIRES_CONFIGURATION = "requires_configuration"
    UNSUPPORTED = "unsupported"

    def __str__(self) -> str:
        return str(self.value)
