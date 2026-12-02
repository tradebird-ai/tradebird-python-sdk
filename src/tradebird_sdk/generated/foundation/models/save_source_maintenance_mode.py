from enum import StrEnum


class SaveSourceMaintenanceMode(StrEnum):
    IMPORT_ONCE = "import_once"
    MAINTAINED = "maintained"

    def __str__(self) -> str:
        return str(self.value)
