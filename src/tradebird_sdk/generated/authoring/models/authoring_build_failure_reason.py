from enum import StrEnum


class AuthoringBuildFailureReason(StrEnum):
    AUTHORITY_EXPIRED = "authority_expired"
    CAPACITY_EXCEEDED = "capacity_exceeded"
    CLEANUP_FAILED = "cleanup_failed"
    COMMAND_FAILED = "command_failed"
    RUNTIME_ERROR = "runtime_error"
    STARTUP_TIMEOUT = "startup_timeout"
    WORKER_EXITED = "worker_exited"

    def __str__(self) -> str:
        return str(self.value)
