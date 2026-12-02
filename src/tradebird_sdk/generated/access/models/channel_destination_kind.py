from enum import StrEnum


class ChannelDestinationKind(StrEnum):
    CHANNEL = "channel"
    GROUP_CHAT = "group_chat"
    PERSON = "person"

    def __str__(self) -> str:
        return str(self.value)
