from enum import StrEnum


class CodingModel(StrEnum):
    CLAUDE_HAIKU_5_5 = "claude-haiku-5-5"
    CLAUDE_OPUS_5_5 = "claude-opus-5-5"
    CLAUDE_SONNET_5_5 = "claude-sonnet-5-5"

    def __str__(self) -> str:
        return str(self.value)
