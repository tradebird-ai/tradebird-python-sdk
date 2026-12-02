from enum import StrEnum


class CompanyCreditReceiptCategory(StrEnum):
    AGENTS = "agents"
    BUILDING = "building"
    BUYERS = "buyers"
    COMPUTE = "compute"
    CONNECTIONS = "connections"
    INFERENCE = "inference"
    MAILBOX = "mailbox"
    STORAGE = "storage"
    TESTING = "testing"

    def __str__(self) -> str:
        return str(self.value)
