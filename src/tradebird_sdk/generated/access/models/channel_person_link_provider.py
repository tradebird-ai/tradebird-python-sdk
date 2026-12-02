from enum import StrEnum


class ChannelPersonLinkProvider(StrEnum):
    SLACK = "slack"
    TEAMS = "teams"

    def __str__(self) -> str:
        return str(self.value)
