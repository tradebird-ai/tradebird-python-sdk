from enum import StrEnum


class SupplierWebsiteCheckResult(StrEnum):
    BLOCKED = "blocked"
    FOUND = "found"
    MISSING = "missing"
    NOT_CHECKED = "not_checked"
    TOO_LARGE = "too_large"
    UNREACHABLE = "unreachable"
    UNSUPPORTED_CONTENT = "unsupported_content"
    WRONG_SUPPLIER = "wrong_supplier"

    def __str__(self) -> str:
        return str(self.value)
