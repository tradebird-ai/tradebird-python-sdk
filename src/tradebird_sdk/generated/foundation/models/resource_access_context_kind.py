from enum import StrEnum


class ResourceAccessContextKind(StrEnum):
    AGENT = "agent"
    BUYING_SPACE = "buying_space"
    COMPANY = "company"
    FOLDER = "folder"
    PERSONAL = "personal"

    def __str__(self) -> str:
        return str(self.value)
