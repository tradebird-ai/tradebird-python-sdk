from enum import StrEnum


class PersonalPreferencesPrimaryGoal(StrEnum):
    BOTH = "both"
    BUYING = "buying"
    OTHER = "other"
    SELLING = "selling"

    def __str__(self) -> str:
        return str(self.value)
