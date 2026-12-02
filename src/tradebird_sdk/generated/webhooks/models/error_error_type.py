from enum import StrEnum


class ErrorErrorType(StrEnum):
    AUTHENTICATION_ERROR = "authentication_error"
    AUTHORIZATION_ERROR = "authorization_error"
    CONFLICT_ERROR = "conflict_error"
    GONE_ERROR = "gone_error"
    INVALID_REQUEST_ERROR = "invalid_request_error"
    NOT_FOUND_ERROR = "not_found_error"
    RATE_LIMIT_ERROR = "rate_limit_error"
    SERVER_ERROR = "server_error"
    UNAVAILABLE_ERROR = "unavailable_error"

    def __str__(self) -> str:
        return str(self.value)
