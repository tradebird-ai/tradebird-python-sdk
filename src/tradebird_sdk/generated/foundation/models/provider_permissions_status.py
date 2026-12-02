from enum import StrEnum


class ProviderPermissionsStatus(StrEnum):
    NOT_APPLICABLE = "not_applicable"
    NOT_REPORTED = "not_reported"
    REPORTED = "reported"

    def __str__(self) -> str:
        return str(self.value)
