from enum import StrEnum


class WorkspaceSettingsUpdateTradebirdPalette(StrEnum):
    BLUE = "blue"
    CORAL = "coral"
    GOLD = "gold"
    SLATE = "slate"
    TEAL = "teal"
    VIOLET = "violet"

    def __str__(self) -> str:
        return str(self.value)
