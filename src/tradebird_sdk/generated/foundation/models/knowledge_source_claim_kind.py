from enum import StrEnum


class KnowledgeSourceClaimKind(StrEnum):
    FACT = "fact"
    HUMAN_EDIT = "human_edit"
    INFERENCE = "inference"
    QUOTE = "quote"
    SUMMARY = "summary"

    def __str__(self) -> str:
        return str(self.value)
