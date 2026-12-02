from enum import StrEnum


class ChannelInstallationProvider(StrEnum):
    SLACK = "slack"
    TEAMS = "teams"

    def __str__(self) -> str:
        return str(self.value)
