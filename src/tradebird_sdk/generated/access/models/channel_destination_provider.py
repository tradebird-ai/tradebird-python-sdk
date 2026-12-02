from enum import StrEnum


class ChannelDestinationProvider(StrEnum):
    SLACK = "slack"
    TEAMS = "teams"

    def __str__(self) -> str:
        return str(self.value)
