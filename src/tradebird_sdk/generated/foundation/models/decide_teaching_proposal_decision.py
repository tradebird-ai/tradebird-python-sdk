from enum import StrEnum


class DecideTeachingProposalDecision(StrEnum):
    ACCEPT = "accept"
    DISMISS = "dismiss"

    def __str__(self) -> str:
        return str(self.value)
